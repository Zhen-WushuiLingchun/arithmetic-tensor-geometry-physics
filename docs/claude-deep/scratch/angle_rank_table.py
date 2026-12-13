# -*- coding: utf-8 -*-
"""Hadamard 行走在 N 环上的独立相位数 d(N)（数值，PSLQ）与 Weil 多项式的 2-adic Newton 斜率（精确）。

d(N) := rank_Q <theta_1,...,theta_m, pi> - 1，其中 sin(theta_k) = sin(2 pi k/N)/sqrt(2)。
做法：依次加入 theta_k，用 PSLQ 检验它是否落在已选相位与 pi 的有理张成里。
PSLQ 只是数值证据：找到的关系再用 200 位精度复核；找不到关系不等于证明无关系。
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 200
MAXC = 10**5

def angle_rank(N):
    ks = range(1, (N - 1) // 2 + 1)
    th = []
    for k in ks:
        s = mp.sin(2 * mp.pi * k / N)
        th.append(mp.asin(s / mp.sqrt(2)))
    basis, rels = [], []
    for i, t in enumerate(th):
        if abs(t) < mp.mpf(10) ** (-150):
            continue
        r = mp.pslq(basis + [t, mp.pi], maxcoeff=MAXC, maxsteps=200000)
        if r is None or r[len(basis)] == 0:
            basis.append(t)
        else:
            chk = sum(c * v for c, v in zip(r, basis + [t, mp.pi]))
            assert abs(chk) < mp.mpf(10) ** (-150)
            rels.append((i + 1, r))
    return len(basis), len(th), rels

def weil_data(N):
    """M = sqrt(2) U 的特征多项式（整系数）及其 2-adic Newton 斜率。"""
    mu = sp.symbols('mu')
    M = sp.zeros(2 * N, 2 * N)
    Hc = [[1, 1], [1, -1]]
    for j in range(N):
        for ci in range(2):
            for co in range(2):
                jo = (j + 1) % N if co == 0 else (j - 1) % N
                M[2 * jo + co, 2 * j + ci] += Hc[co][ci]
    chi = sp.Poly(M.charpoly(mu).as_expr(), mu)
    co = chi.all_coeffs()[::-1]
    pts = [(i, sp.multiplicity(2, c)) for i, c in enumerate(co) if c != 0]
    # 下凸包
    hull = []
    for p in pts:
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= (p[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(p)
    slopes = {}
    for a, b in zip(hull, hull[1:]):
        s = sp.Rational(a[1] - b[1], b[0] - a[0])  # 根的赋值
        slopes[s] = slopes.get(s, 0) + (b[0] - a[0])
    return sp.factor(chi.as_expr()), slopes

print(" N | 相位数 | d(N) | M 的本征值 2-adic 赋值(重数)        | 备注")
for N in range(3, 22):
    d, m, rels = angle_rank(N)
    fac, slopes = weil_data(N) if N <= 13 else (None, None)
    note = "精确周期（超奇异型）" if d == 0 else ""
    sl = ", ".join(f"{k}:{v}" for k, v in sorted(slopes.items())) if slopes else "-"
    print(f"{N:2d} | {m:6d} | {d:4d} | {sl:36s} | {note}")
    if N in (5, 7, 8):
        print("     chi_M =", fac)
        for k, r in rels:
            print(f"     关系(k={k}):", r)

# N=7 的精确结构：e^{2 i theta_k} = zeta_7^a * u^{±1}，u = (-3 + i sqrt 7)/4
mp.mp.dps = 50
u = (-3 + 1j * mp.sqrt(7)) / 4
z7 = mp.e ** (2j * mp.pi / 7)
print("\nN=7: e^{2iθ_k} 与 ζ_7^a u^{±1} 的匹配：")
for k in (1, 2, 3):
    th = mp.asin(mp.sin(2 * mp.pi * k / 7) / mp.sqrt(2))
    x = mp.e ** (2j * th)
    best = min(((abs(x - z7 ** a * u ** s), a, s) for a in range(7) for s in (1, -1)), key=lambda q: q[0])
    print(f"  k={k}: 最小偏差 {mp.nstr(best[0], 5)}，a={best[1]}，指数 {best[2]}")
x = sp.symbols('x')
print("  u 的极小多项式:", sp.minimal_polynomial((-3 + sp.I * sp.sqrt(7)) / 4, x), "；(1+i√7)/2 是 F_2 上迹为 1 的普通椭圆曲线的 Frobenius 本征值，u = π^2/2")
