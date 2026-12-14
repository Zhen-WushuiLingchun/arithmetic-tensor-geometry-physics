import sys, time, numpy as np
sys.path.insert(0, '.')
from rb_sub2_core import *
m, n = int(sys.argv[1]), int(sys.argv[2]); cplx = sys.argv[3] == 'c'; seed = int(sys.argv[4])
P = Prob(m, n, cplx); rng = np.random.default_rng(seed)
t0 = time.time()
B, G = rand_BG(P, rng, 1.0)
x = init_from_W(P, B, G)
for eps in [1e-2, 1e-3, 1e-4]:
    x = solve(P, x, eps)
    p, r = feasible_p(P, x, eps)
    print(f"eps={eps:g} p={p:.6e} p/eps={p/eps:.5f} (1-F)/eps={r:.6f} t={time.time()-t0:.1f}", flush=True)
