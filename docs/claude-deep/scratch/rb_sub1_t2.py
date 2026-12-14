# -*- coding: utf-8 -*-
# Task 2: recursive construction, singular values of I - W in mpmath
import sys, time, mpmath as mp
from multiprocessing import Pool

def construct(m, n, S, tbase):
    """returns (B,G) as mp matrices. S = separation factor per level."""
    if n == m:
        return mp.eye(m), mp.eye(m)
    if n >= 2*m:
        t = mp.mpf(tbase)
        B = mp.zeros(m, n); G = mp.zeros(n, m)
        for i in range(m):
            B[i, i] = 1; G[i, i] = 1; G[m+i, i] = t
        return B, G
    z = n - m
    Bp, Gp = construct(m - z, m, S, tbase)    # Bp: (m-z) x m, Gp: m x (m-z)
    P = mp.mnorm(Bp, 'f') * mp.mnorm(Gp, 'f')
    delta = 1/(P*S)
    t = P*S/delta                              # t*delta = P*S
    # E: orthonormal basis of complement of rowspace(Bp)
    # Gram-Schmidt on rows of Bp then standard basis
    basis = []
    def gs(v):
        for u in basis:
            c = sum(u[k]*v[k] for k in range(m)); v = [v[k]-c*u[k] for k in range(m)]
        return v
    for i in range(m - z):
        v = gs([Bp[i, k] for k in range(m)]); nv = mp.sqrt(sum(x*x for x in v))
        basis.append([x/nv for x in v])
    E = []
    for i in range(m):
        e = [mp.mpf(0)]*m; e[i] = mp.mpf(1)
        v = gs(e); nv = mp.sqrt(sum(x*x for x in v))
        if nv > mp.mpf('1e-6'):
            v = [x/nv for x in v]; basis.append(v); E.append(v)
        if len(E) == z: break
    assert len(E) == z
    B = mp.zeros(m, n); G = mp.zeros(n, m)
    for i in range(z):
        for k in range(m): B[i, k] = delta*E[i][k]
    for i in range(m - z):
        for k in range(m): B[z+i, k] = Bp[i, k]
    for r in range(m):
        for c in range(m - z): G[r, z+c] = Gp[r, c]
    for i in range(z): G[m+i, i] = t
    return B, G

def depthscales(m, n):
    if n == m or n >= 2*m: return 1
    return 1 + depthscales(m-(n-m), m)

def run(args):
    m, n, S, tbase = args
    t0 = time.time()
    # crude precision estimate
    mp.mp.dps = 60
    B, G = construct(m, n, S, tbase)
    big = mp.log10(mp.mnorm(B, 'f')*mp.mnorm(G, 'f'))
    mp.mp.dps = int(4*big) + 60
    B, G = construct(m, n, S, tbase)
    D = m*n
    N = mp.eye(D)
    for a in range(m):
        for b in range(n):
            for c in range(m):
                for d in range(n):
                    N[a*n+b, c*n+d] -= B[a, d]*G[b, c]
    s = mp.svd_r(N, compute_uv=False)
    s = sorted([s[i] for i in range(D)])
    return m, n, S, tbase, float(big), mp.mp.dps, [mp.nstr(x, 4) for x in s], [float(mp.log10(x)) if x > 0 else -999 for x in s], time.time()-t0

if __name__ == "__main__":
    cases = [(2,3),(3,4),(3,5),(4,5),(4,6),(4,7),(5,7),(5,8),(6,8),(6,9),(7,10)]
    if len(sys.argv) > 1: cases = [tuple(map(int, c.split(','))) for c in sys.argv[1].split(';')]
    jobs = []
    for (m, n) in cases:
        for (S, tb) in [(mp.mpf(10)**3, 10**3), (mp.mpf(10)**6, 10**6)]:
            jobs.append((m, n, S, tb))
    jobs.sort(key=lambda j: -j[0]*j[1])
    with Pool(min(22, len(jobs))) as pool:
        for r in pool.imap_unordered(run, jobs):
            m, n, S, tb, big, dps, sv, lg, dt = r
            print(f"({m},{n}) D={m*n} S=1e{int(mp.log10(S))} tbase={tb:.0e} log10|B||G|={big:.1f} dps={dps} [{dt:.0f}s]")
            print("   log10 sv:", " ".join(f"{x:.1f}" for x in lg), flush=True)
