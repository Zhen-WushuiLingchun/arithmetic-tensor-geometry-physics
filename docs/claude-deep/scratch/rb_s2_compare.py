"""Stage-two comparison helpers: threshold formulas, tex char-poly claim, slope weighted inequality."""
import numpy as np

def stage1(m, n):
    if m == n:
        return m*(m-1)//2
    z = n-m
    r = m % z or z           # 0<r<=zeta
    return (m*n + r*(z-r))//2

def note(m, n):
    if m == n:
        return m*(m-1)//2
    r = n-m; s = m % r
    return (m*n + s*(r-s))//2

def note_sum(m, n):
    r = n-m
    return sum(r*max(m-a*r, 0) for a in range(m+1))

print("(m,n)  D  stage1  note  note_sum  Rmin")
for m, n in [(2,3),(3,4),(3,5),(4,6),(4,7),(5,7),(5,8)]:
    print((m,n), m*n, stage1(m,n), note(m,n), note_sum(m,n), m*n-m*(m+1)//2)
bad = [(m,n) for m in range(1,80) for n in range(m,200)
       if stage1(m,n)!=note(m,n) or (n>m and note(m,n)!=note_sum(m,n))]
print("mismatches m<80,n<200:", bad)

# tex border.tex l.52: det(zI-W_pad) = prod(z-l_i) prod_{i<j}(z^2-l_i l_j), l = eig(GB) (n x n padded)
rng = np.random.default_rng(1)
worst = 0
for m, n in [(2,3),(2,4),(3,5),(3,3),(4,6)]:
    for _ in range(20):
        B = np.zeros((n,n),complex); G = np.zeros((n,n),complex)
        B[:m,:] = rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
        G[:,:m] = rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
        W = np.einsum('ad,bc->abcd',B,G).reshape(n*n,n*n)
        lam = np.linalg.eigvals(G@B)
        pred = np.poly(np.concatenate([lam]+[np.array([np.sqrt(lam[i]*lam[j]),-np.sqrt(lam[i]*lam[j])])
                       for i in range(n) for j in range(i+1,n)]))
        act = np.poly(W)
        worst = max(worst, np.max(np.abs(pred-act))/np.max(np.abs(act)))
print("char-poly identity, max rel coeff error:", f"{worst:.2e}")

# relay-slope l.10 / border.tex l.229-236: J*||Y||^2 >= m^2(m^2-1), J = sum w_ij/(x_j y_i), w_ij = 1-|U_ji|^2/m
def haar(m):
    q, r = np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))
    return q*(np.diag(r)/abs(np.diag(r)))
for m in [2,3,4,6]:
    best = np.inf
    for _ in range(20000):
        U = haar(m); w = 1-abs(U)**2/m
        x = np.exp(rng.normal(size=m)*rng.uniform(0,3)); y = np.exp(rng.normal(size=m)*rng.uniform(0,3))
        J = (w/np.outer(y, x)).sum()     # w[i,j]/(x_j y_i)
        best = min(best, J*x.sum()*y.sum()/(m*m*(m*m-1)))
    print(f"m={m}: min J||Y||^2/(m^2(m^2-1)) over 20000 random = {best:.6f}")
