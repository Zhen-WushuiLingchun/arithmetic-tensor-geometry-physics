"""rb_sub2 core: maximise p = ||X||^2/(||H||+||W||)^2 s.t. F = |TrX|^2/(D||X||^2) >= 1-eps,
X = H + W, rank H <= R (H = U V^*), W[(a,b),(c,d)] = B[a,d] G[b,c].
Augmented Lagrangian on g = log(1-F) - log(eps) <= 0, inner L-BFGS (scipy) with torch autograd."""
import numpy as np, torch, scipy.optimize as so
torch.set_num_threads(1)

def build_W(B, G):
    m, n = B.shape
    return torch.einsum('ad,bc->abcd', B, G).reshape(m*n, m*n)

class Prob:
    def __init__(s, m, n, cplx=True):
        s.m, s.n, s.D, s.R, s.cplx = m, n, m*n, m*(n-m), cplx
        s.shapes = [(m, n), (n, m), (s.D, s.R), (s.D, s.R)]
        s.sizes = [a*b for a, b in s.shapes]
        s.N = sum(s.sizes) * (2 if cplx else 1)
    def unpack(s, x):
        x = torch.as_tensor(x, dtype=torch.float64)
        out = []; k = 0; tot = sum(s.sizes)
        for (a, b), z in zip(s.shapes, s.sizes):
            re = x[k:k+z].reshape(a, b)
            if s.cplx:
                im = x[tot+k:tot+k+z].reshape(a, b); out.append(torch.complex(re, im))
            else:
                out.append(re.to(torch.complex128))
            k += z
        return out
    def pack(s, B, G, U, V):
        arrs = [np.asarray(A, dtype=complex).ravel() for A in (B, G, U, V)]
        v = np.concatenate(arrs)
        return np.concatenate([v.real, v.imag]) if s.cplx else v.real.copy()
    def mats(s, x):
        B, G, U, V = s.unpack(x)
        W = build_W(B, G); H = U @ V.conj().T
        return B, G, U, V, W, H
    def quant(s, x):
        B, G, U, V, W, H = s.mats(x)
        X = H + W
        nX2 = (X.abs()**2).sum(); tr = torch.diagonal(X).sum()
        F = (tr.abs()**2) / (s.D * nX2)
        oneF = 1 - F
        # more accurate 1-F: ||X - (trX/D) I||^2/||X||^2
        X0 = X - (tr / s.D) * torch.eye(s.D, dtype=X.dtype)
        oneF = (X0.abs()**2).sum() / nX2
        nH = torch.sqrt((H.abs()**2).sum()); nW = torch.sqrt((W.abs()**2).sum())
        p = nX2 / (nH + nW)**2
        gauge = (torch.log((tr / s.D).abs()))**2 + (torch.log((B.abs()**2).sum()) - torch.log((G.abs()**2).sum()))**2 \
            + 1e-3*(torch.log((U.abs()**2).sum()) - torch.log((V.abs()**2).sum()))**2
        return p, oneF, gauge

def solve(P, x0, eps, iters=12, mu0=10.0, maxiter=3000, verbose=False):
    lam, mu = 0.0, mu0; x = np.array(x0, float); le = np.log(eps)
    def fg(xv):
        xt = torch.tensor(xv, dtype=torch.float64, requires_grad=True)
        p, oneF, gauge = P.quant(xt)
        g = torch.log(oneF) - le
        t = torch.clamp(lam + mu*g, min=0)
        L = -torch.log(p) + (t**2 - lam**2)/(2*mu) + 1e-4*gauge
        L.backward()
        return L.item(), xt.grad.numpy().copy()
    for it in range(iters):
        r = so.minimize(fg, x, jac=True, method='L-BFGS-B', options=dict(maxiter=maxiter, maxcor=30, ftol=1e-15, gtol=1e-11))
        x = r.x
        with torch.no_grad():
            p, oneF, _ = P.quant(torch.tensor(x))
        g = np.log(oneF.item()) - le
        lam = max(0.0, lam + mu*g)
        if g > 1e-6: mu = min(mu*4, 1e8)
        if verbose: print(it, p.item(), oneF.item()/eps, lam, mu)
    return x

def evaluate(P, x):
    with torch.no_grad():
        p, oneF, _ = P.quant(torch.tensor(x))
    return p.item(), oneF.item()

def feasible_p(P, x, eps):
    """Report p only if feasible; if slightly infeasible, shrink X's traceless part by moving H toward
    (trX/D)I - W ... (no: keep honest) -> return p and ratio (1-F)/eps."""
    p, oneF = evaluate(P, x)
    return p, oneF/eps

def init_from_W(P, B, G, c=1.0, rng=None):
    """H = best rank-R approx of c*I - W (truncated SVD)."""
    W = np.einsum('ad,bc->abcd', B, G).reshape(P.D, P.D)
    M = c*np.eye(P.D) - W
    u, sv, vh = np.linalg.svd(M)
    r = P.R
    U = u[:, :r]*np.sqrt(sv[:r]); V = (vh[:r].conj().T)*np.sqrt(sv[:r])
    if not P.cplx:
        B, G, U, V = B.real, G.real, U.real, V.real
    return P.pack(B, G, U, V)

def rand_BG(P, rng, scale):
    m, n = P.m, P.n
    if P.cplx:
        B = (rng.standard_normal((m, n)) + 1j*rng.standard_normal((m, n)))/np.sqrt(2)
        G = (rng.standard_normal((n, m)) + 1j*rng.standard_normal((n, m)))/np.sqrt(2)
    else:
        B = rng.standard_normal((m, n)); G = rng.standard_normal((n, m))
    return B*np.sqrt(scale), G*np.sqrt(scale)
