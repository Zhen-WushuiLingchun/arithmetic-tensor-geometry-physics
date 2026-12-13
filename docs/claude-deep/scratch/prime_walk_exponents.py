# -*- coding: utf-8 -*-
"""素数格环上的量子行走：首次达标步数 N_δ = min{q : L_a(q) <= δ} 的数值。

偶数步 q = 2m 的闭式（ψ_k = 2mφ_k，t_k = sqrt((1-a)/a) tan φ_k，S = sum_k sin²(ψ_k/2)）：
    L(2m) = (8 p S - 16 S²)/p² - (2 sum_k sin ψ_k · t_k)² / p² 。
奇数步的 L 有正下界，所以 δ 小时只需看偶数步。

D. 记录值与指数：预期 N_δ ≈ δ^(-r/2)，r 是本征值群模挠的秩。
E. 固定 δ 时 N_δ 对 a 的依赖；p = 7 时 a = 1/2 与 a_N = 4N/(8N+1) 的交叉。
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 50

def setup(p, a):
    """返回 (γ_hi, γ_lo, t)：γ_k = φ_k/π 拆成高低两段，保证 m·γ_hi 在双精度里精确。"""
    a = mp.mpf(a)
    hi, lo, t = [], [], []
    for k in range(1, (p - 1) // 2 + 1):
        th = 2 * mp.pi * k / p
        phi = mp.asin(mp.sqrt(a) * mp.sin(th))
        g = phi / mp.pi
        gh = mp.floor(g * 2 ** 26) / 2 ** 26
        hi.append(float(gh)); lo.append(float(g - gh))
        t.append(float(mp.sqrt((1 - a) / a) * mp.tan(phi)))
    return np.array(hi), np.array(lo), np.array(t)

def L_even(p, par, m):
    hi, lo, t = par
    m = m.astype(np.float64)[:, None]
    frac = np.mod(m * hi, 1.0) + m * lo
    psi = 2 * np.pi * (frac - np.round(frac))
    S = np.sum(np.sin(psi / 2) ** 2, axis=1)
    v = 2 * np.sum(np.sin(psi) * t, axis=1)
    return (8 * p * S - 16 * S * S) / p ** 2 - v * v / p ** 2

def records(p, a, M, chunk=2_000_000):
    par = setup(p, a)
    best = np.inf; rec = []
    for start in range(1, M + 1, chunk):
        m = np.arange(start, min(start + chunk, M + 1))
        L = L_even(p, par, m)
        run = np.minimum.accumulate(np.minimum(L, best))
        prev = np.concatenate([[best], run[:-1]])
        idx = np.nonzero(L < prev)[0]
        rec.extend((2 * int(m[i]), float(L[i])) for i in idx)
        best = run[-1]
    return rec

def N_delta(rec, delta):
    for q, L in rec:
        if L <= delta:
            return q
    return None

# ============================================================ D
print("D. 首次达标步数与指数（只看偶数步；m ≤ 2·10^7）")
a168 = mp.mpf(4 * 168) / (8 * 168 + 1)
a1351 = mp.mpf(4 * 1351) / (8 * 1351 + 1)
cases = [(3, mp.mpf(1) / 2, 0.5, "a=1/2"), (5, mp.mpf(1) / 2, 1.0, "a=1/2"), (7, mp.mpf(1) / 2, 0.5, "a=1/2"),
         (7, mp.mpf(3) / 10, 1.5, "a=3/10"), (7, a168, 1.5, "a=672/1345"), (7, a1351, 1.5, "a=5404/10809"),
         (11, mp.mpf(1) / 2, 2.5, "a=1/2"), (13, mp.mpf(1) / 2, 3.0, "a=1/2")]
deltas = [10.0 ** (-e) for e in range(1, 11)]
allrec = {}
for p, a, expo, name in cases:
    rec = records(p, a, 20_000_000)
    allrec[(p, name)] = rec
    row = [N_delta(rec, d) for d in deltas]
    # 用记录值拟合斜率：log q 对 log(1/L)
    pts = [(np.log(1 / L), np.log(q)) for q, L in rec if L < 1e-2 and q > 50]
    if len(pts) >= 4:
        X = np.array([x for x, _ in pts]); Y = np.array([y for _, y in pts])
        slope = np.polyfit(X, Y, 1)[0]
    else:
        slope = float('nan')
    print(f"  p={p}, {name}（预期指数 {expo}）: 记录 {len(rec)} 个，拟合斜率 {slope:.3f}")
    print("     N_δ, δ=1e-1..1e-10:", row)

# ============================================================ E
print("\nE. 固定 δ 时 N_δ 对 a 的依赖（p = 7）")
def N_of_a(p, a_float, delta, Mmax=40000):
    par = setup(p, a_float)
    L = L_even(p, par, np.arange(1, Mmax + 1))
    idx = np.nonzero(L <= delta)[0]
    return 2 * int(idx[0] + 1) if len(idx) else None
for delta in (0.05, 0.01, 0.002):
    grid = np.linspace(0.49, 0.51, 801)
    vals = [N_of_a(7, float(a), delta) for a in grid]
    jumps = sum(1 for i in range(1, len(vals)) if vals[i] != vals[i - 1])
    mid = N_of_a(7, 0.5, delta)
    # 在 1/2 附近保持常数的区间
    i0 = 400; lo = i0; hi = i0
    while lo > 0 and vals[lo - 1] == mid: lo -= 1
    while hi < 800 and vals[hi + 1] == mid: hi += 1
    print(f"  δ={delta}: a ∈ [0.49, 0.51] 的 801 个格点上 N_δ 取 {len(set(vals))} 个不同的值，跳变 {jumps} 次；"
          f"N_δ(1/2) = {mid}，在 [{grid[lo]:.5f}, {grid[hi]:.5f}] 上不变；最大值 {max(v for v in vals if v)}")
print("  a = 1/2 与 a_N 的对照（η = 1/2 - a_N = 1/(2(8N+1))）：")
r_half = allrec[(7, "a=1/2")]; r168 = allrec[(7, "a=672/1345")]; r1351 = allrec[(7, "a=5404/10809")]
print(f"    η(168) = {float(1 / (2 * (8 * 168 + 1))):.3e}，η(1351) = {float(1 / (2 * (8 * 1351 + 1))):.3e}")
print("    δ        N_δ(1/2)   N_δ(a_168)   N_δ(a_1351)")
for e in np.arange(1, 9.01, 0.5):
    d = 10.0 ** (-e)
    print(f"    1e-{e:<4} {str(N_delta(r_half, d)):>9} {str(N_delta(r168, d)):>12} {str(N_delta(r1351, d)):>13}")
