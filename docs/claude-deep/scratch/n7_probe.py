# -*- coding: utf-8 -*-
"""N=7 的异常核查：三个相位之间是否有整数关系？记录误差用高精度复算。"""
import math
import numpy as np
import mpmath as mp
mp.mp.dps = 60
for N in (5, 7, 9, 11):
    ks = range(1, (N - 1) // 2 + 1)
    th = [mp.asin(mp.sin(2 * mp.pi * k / N) / mp.sqrt(2)) for k in ks]
    rel = mp.pslq(th + [mp.pi], maxcoeff=10**6, maxsteps=10**6)
    print(f"N={N}: theta_k/pi =", [mp.nstr(t / mp.pi, 18) for t in th])
    print("      PSLQ 整数关系 (theta_1..theta_m, pi):", rel)

N = 7
th = [mp.asin(mp.sin(2 * mp.pi * k / N) / mp.sqrt(2)) for k in (1, 2, 3)]
a = np.array([float(x / (2 * mp.pi)) for x in th])
best, recs = 10.0, []
chunk = 4_000_000
for start in range(2, 100_000_000, 2 * chunk):
    t = np.arange(start, start + 2 * chunk, 2, dtype=np.float64)
    d = np.zeros_like(t)
    for ai in a:
        f = t * ai
        d = np.maximum(d, np.abs(f - np.rint(f)))
    run = np.minimum.accumulate(d)
    for i in np.nonzero(d == run)[0]:
        ti = int(t[i])
        e = float(2 * max(abs(mp.sin(ti * x / 2)) for x in th))
        if e < best:
            best = e
            recs.append((ti, e))
print("N=7 记录（高精度复算）:")
for ti, e in recs:
    print(f"  t={ti:10d}  eps={e:.6e}  eps*t^(1/3)={e*ti**(1/3):8.4f}  eps*t^(1/2)={e*ti**0.5:8.4f}  eps*t={e*ti:10.3f}")
