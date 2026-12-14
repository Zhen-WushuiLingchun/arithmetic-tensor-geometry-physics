import sys, os, pickle, numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rb_sub2_core import *
np.set_printoptions(precision=5, suppress=True, linewidth=160)
out = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rb_sub2_results.pkl'), 'rb'))
EPS = [1e-2, 1e-3, 1e-4, 1e-5]
best = {}; times = {}
for (m, n, cplx, route, seed, res, t) in out:
    times.setdefault((m, n), []).append(t)
    if 'err' in res: print('ERR', m, n, cplx, route, seed, res['err']); continue
    for e, (p, r, x) in res.items():
        if r > 1 + 1e-5: continue   # infeasible beyond tolerance
        k = (m, n, cplx, route, e)
        allv = best.setdefault(k, [])
        allv.append((p, r, x, seed))
print("best p/eps per (size, field, route, eps); also #runs within 1e-6 rel of the best / #feasible runs")
gbest = {}
for k in sorted(best):
    v = sorted(best[k], key=lambda z: -z[0]); pb = v[0][0]
    nclose = sum(1 for z in v if z[0] > pb*(1-1e-6))
    m, n, cplx, route, e = k
    print(f"({m},{n}) {'C' if cplx else 'R'} {route:6s} eps={e:.0e}  p={pb:.8e}  p/eps={pb/e:.7f}  (1-F)/eps={v[0][1]:.8f}  hits {nclose}/{len(v)}")
    g = gbest.get((m, n, e))
    if g is None or pb > g[0]: gbest[(m, n, e)] = (pb, v[0][1], v[0][2], cplx, route)
print("\nOverall best and Richardson-style extrapolation p/eps = a + b*eps (from last two eps)")
for (m, n) in [(2, 4), (2, 5), (2, 6), (3, 6), (3, 7)]:
    vals = [(e, gbest[(m, n, e)][0]/e) for e in EPS if (m, n, e) in gbest]
    s = "  ".join(f"{e:.0e}:{v:.7f}" for e, v in vals)
    (e1, v1), (e2, v2) = vals[-2], vals[-1]
    b = (v1-v2)/(e1-e2); a = v2 - b*e2
    print(f"({m},{n}) D={m*n} R={m*(n-m)}  {s}   extrap a={a:.7f} slope b={b:.4f}")
pickle.dump({k: v for k, v in gbest.items()}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rb_sub2_best.pkl'), 'wb'))
print("\nwall per job (s): ", {k: (round(min(v), 1), round(max(v), 1)) for k, v in times.items()})
