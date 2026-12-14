"""Structure of best solutions at smallest eps, and check of the H-reduction (fixed W)."""
import sys, os, pickle, numpy as np, torch, scipy.optimize as so
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rb_sub2_core import *
np.set_printoptions(precision=4, suppress=True, linewidth=180)
gbest = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rb_sub2_best.pkl'), 'rb'))

def solve_H_only(P, x, eps, iters=12):
    """Re-optimise only U,V (H) with W frozen, AL as in core.solve."""
    nBG = P.sizes[0] + P.sizes[1]; tot = sum(P.sizes)
    mask = np.ones(P.N, bool); mask[:nBG] = False
    if P.cplx: mask[tot:tot+nBG] = False
    x = x.copy(); lam, mu = 0.0, 10.0; le = np.log(eps)
    def fg(y):
        xx = x.copy(); xx[mask] = y
        xt = torch.tensor(xx, requires_grad=True)
        p, oneF, gauge = P.quant(xt); g = torch.log(oneF) - le
        t = torch.clamp(lam + mu*g, min=0)
        L = -torch.log(p) + (t**2 - lam**2)/(2*mu)
        L.backward(); return L.item(), xt.grad.numpy()[mask].copy()
    y = x[mask]
    for it in range(iters):
        y = so.minimize(fg, y, jac=True, method='L-BFGS-B', options=dict(maxiter=4000, maxcor=30, ftol=1e-15, gtol=1e-11)).x
        xx = x.copy(); xx[mask] = y
        p, oneF = evaluate(P, xx); g = np.log(oneF) - le
        lam = max(0, lam + mu*g)
        if g > 1e-6: mu = min(4*mu, 1e8)
    x[mask] = y; return x

def svd_route(P, W, eps):
    """H = trunc_R(c I - W + 0) for scalar c (complex); max p s.t. 1-F<=eps, scan c."""
    D, R = P.D, P.R
    def q(c):
        M = c*np.eye(D) - W; u, s, vh = np.linalg.svd(M)
        H = (u[:, :R]*s[:R]) @ vh[:R]; X = H + W
        tr = np.trace(X); oneF = np.linalg.norm(X - tr/D*np.eye(D))**2/np.linalg.norm(X)**2
        p = np.linalg.norm(X)**2/(np.linalg.norm(H)+np.linalg.norm(W))**2
        return p, oneF
    best = (0, None, None)
    for r in np.linspace(0.2, 5, 400):
        for ph in np.linspace(-0.3, 0.3, 13):
            c = r*np.exp(1j*ph); p, o = q(c)
            if o <= eps and p > best[0]: best = (p, o, c)
    return best

for (m, n) in [(2, 4), (2, 5), (2, 6), (3, 6), (3, 7)]:
    e = min(k[2] for k in gbest if k[:2] == (m, n))
    p, r, x, cplx, route = gbest[(m, n, e)]
    P = Prob(m, n, cplx)
    B, G, U, V, W, H = [A.detach().numpy() for A in P.mats(x)]
    X = H + W; c = np.trace(X)/P.D
    # normalise: Tr X / D = 1 (scale all), and ||B|| = ||G||
    B, G, H, W, X = B/c, G, H/c, W/c, X/c
    a = np.sqrt(np.linalg.norm(G)/np.linalg.norm(B)); B, G = B*a, G/a
    print(f"===== ({m},{n}) eps={e:g} field={'C' if cplx else 'R'} route={route} p={p:.8e} p/eps={p/e:.7f}")
    print("normalised so Tr X/D = 1, ||B||=||G||")
    print("||W||_F =", np.linalg.norm(W), " ||H||_F =", np.linalg.norm(H), " ||X||_F^2/D =", np.linalg.norm(X)**2/P.D)
    print("sing. values of I - W :", np.linalg.svd(np.eye(P.D) - W, compute_uv=False))
    print("sing. values of H     :", np.linalg.svd(H, compute_uv=False)[:P.R+1])
    print("sing. values of B :", np.linalg.svd(B, compute_uv=False), "  of G :", np.linalg.svd(G, compute_uv=False))
    BG = B @ G; GB = G @ B
    print("BG =\n", BG)
    print("eig(BG) =", np.linalg.eigvals(BG), " sv(BG) =", np.linalg.svd(BG, compute_uv=False))
    print("sv(GB) =", np.linalg.svd(GB, compute_uv=False)[:m+1])
    # principal angles: row space of B vs column space of G (both in C^n)
    Qb = np.linalg.qr(B.conj().T)[0]; Qg = np.linalg.qr(G)[0]
    print("cos principal angles rowsp(B) vs colsp(G):", np.linalg.svd(Qb.conj().T @ Qg, compute_uv=False))
    print("cos principal angles rowsp(B) vs colsp(conj G):", np.linalg.svd(Qb.conj().T @ np.linalg.qr(G.conj())[0], compute_uv=False))
    print("B B^* =\n", B @ B.conj().T, "\nG^* G =\n", G.conj().T @ G)
    print("eig(W) (largest |.|):", sorted(np.linalg.eigvals(W), key=lambda z: -abs(z))[:m*m+1])
    E = X - np.eye(P.D)
    print("||X - I||_F =", np.linalg.norm(E), "  eig(X) largest:", sorted(np.linalg.eigvals(X), key=lambda z: -abs(z))[:3])
    if (m, n) in [(2, 4), (3, 6), (2, 5)]:
        xr = solve_H_only(P, x, e); pr, orr = evaluate(P, xr)
        print(f"H-only reopt with W fixed (warm from found H): p/eps={pr/e:.7f} (1-F)/eps={orr/e:.6f}")
        # cold: H from truncated SVD of I - W
        Wt = P.mats(x)[4].detach().numpy()
        B0, G0 = P.unpack(x)[0].numpy(), P.unpack(x)[1].numpy()
        xc = solve_H_only(P, init_from_W(P, B0, G0, c=1.0), e); pc, oc = evaluate(P, xc)
        print(f"H-only reopt with W fixed (cold from trunc SVD of I-W): p/eps={pc/e:.7f} (1-F)/eps={oc/e:.6f}")
        sb = svd_route(P, Wt, e)
        print(f"pure truncated-SVD H=trunc_R(cI-W), best scalar c: p/eps={sb[0]/e:.7f} c={sb[2]}" if sb[1] is not None else "pure trunc-SVD: never feasible at this eps")
    print()
