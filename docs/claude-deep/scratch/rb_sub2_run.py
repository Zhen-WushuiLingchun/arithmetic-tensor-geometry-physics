"""Full search. Routes: 'rand' (random B,G, continuation eps 1e-2..1e-5), 'cold' (random start directly at each eps),
'struct' (structured B,G starts, continuation). Saves best x per (size, route, eps)."""
import sys, os, time, pickle, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rb_sub2_core import *

EPS = [1e-2, 1e-3, 1e-4, 1e-5]

def struct_BG(P, k, t):
    m, n = P.m, P.n
    I = np.zeros((m, n)); I[:, :m] = np.eye(m)
    if k == 0: B, G = I, I.T
    elif k == 1: B, G = I, np.roll(I.T, m, axis=0)          # BG = 0
    elif k == 2: B, G = I, (I.T + np.roll(I.T, m, axis=0))
    elif k == 3:
        B = I; G = np.zeros((n, m)); G[:m] = np.diag([1, -1] + [1]*(m-2))
    elif k == 4:
        B = I; G = np.zeros((n, m)); G[:m] = np.eye(m)[::-1]   # anti-diagonal
    elif k == 5:
        B = np.zeros((m, n)); B[:, m:2*m] = np.eye(m); G = I.T # BG = 0, GB != 0
    return (B*np.sqrt(t)).astype(complex), (G*np.sqrt(t)).astype(complex)

def job(args):
    m, n, cplx, route, seed = args
    P = Prob(m, n, cplx); rng = np.random.default_rng(seed); t0 = time.time()
    res = {}
    try:
        if route in ('rand', 'struct'):
            if route == 'rand':
                B, G = rand_BG(P, rng, 10**rng.uniform(-0.5, 1))
            else:
                k, t = seed % 6, [0.5, 1, 2, 5][(seed // 6) % 4]
                B, G = struct_BG(P, k, t)
                B = B + 1e-2*rand_BG(P, rng, 1)[0]; G = G + 1e-2*rand_BG(P, rng, 1)[1]
            x = init_from_W(P, B, G)
            for eps in EPS:
                x = solve(P, x, eps)
                p, r = evaluate(P, x); res[eps] = (p, r/eps, x.copy())
        else:  # cold
            for eps in EPS[:3]:
                B, G = rand_BG(P, rng, 10**rng.uniform(-0.5, 1.5))
                x = solve(P, init_from_W(P, B, G), eps, iters=16)
                p, r = evaluate(P, x); res[eps] = (p, r/eps, x.copy())
    except Exception as e:
        res['err'] = repr(e)
    return (m, n, cplx, route, seed, res, time.time()-t0)

if __name__ == '__main__':
    sizes = [(2, 4), (2, 5), (2, 6), (3, 6), (3, 7)]
    nr = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    jobs = []
    for (m, n) in sizes:
        for cplx in ([True, False] if (m, n) == (2, 4) else [True, False]):
            for s in range(nr): jobs.append((m, n, cplx, 'rand', 100+s))
            for s in range(nr//2): jobs.append((m, n, cplx, 'cold', 500+s))
            for s in range(24 if (m, n) == (2, 4) else 12): jobs.append((m, n, cplx, 'struct', s))
    jobs.sort(key=lambda j: -(j[0]*j[1]))
    T0 = time.time(); out = []
    with Pool(22) as pool:
        for r in pool.imap_unordered(job, jobs):
            out.append(r)
            if len(out) % 20 == 0: print(len(out), '/', len(jobs), f'{time.time()-T0:.0f}s', flush=True)
    pickle.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rb_sub2_results.pkl'), 'wb'))
    print('total wall', time.time()-T0)
