# -*- coding: utf-8 -*-
"""弦谱矩问题三条推论的补充核查（边界情形）。

(a) 斜率 ∫ x P_N'(x) dμ，N = 1..10：Gauss 点处是否需要微扰 c。
(b) 统一尺度的连续子塔 l = 1..N：是否总有正权解。
(c) 混合模型：预先指定的节点取在别处（区间外、最小的 Gauss 节点附近）；N=2, r=1 的闭式。
(d) 下界的第一个非平凡情形：两条线、比值为代数数、四个矩。
"""
import mpmath as mp

mp.mp.dps = 220
m = lambda k: mp.zeta(2 * k + 3)

def gauss_poly(N):
    A = mp.matrix(N, N); b = mp.matrix(N, 1)
    for i in range(N):
        for j in range(N):
            A[i, j] = m(i + j)
        b[i] = -m(i + N)
    c = mp.lu_solve(A, b)
    return [c[j] for j in range(N)] + [mp.mpf(1)]          # 升幂，首一

def weights(xs, moments=None):
    N = len(xs)
    V = mp.matrix(N, N); rhs = mp.matrix(N, 1)
    for k in range(N):
        for i in range(N):
            V[k, i] = xs[i] ** k
        rhs[k] = m(k) if moments is None else moments[k]
    w = mp.lu_solve(V, rhs)
    return [w[i] for i in range(N)]

def residual(xs, ws, d):
    return max(abs(sum(w * x ** k for x, w in zip(xs, ws)) - m(k)) for k in range(d))

# ---------------------------------------------------------------- (a)
print("(a) Gauss 点处的斜率 ∫ x P_N' dμ（它不为零时不需要微扰 c）")
vals = []
for N in range(1, 11):
    asc = gauss_poly(N)
    slope = sum(j * asc[j] * m(j) for j in range(1, N + 1))
    vals.append(slope)
print("  N=1..10:", [mp.nstr(v, 6) for v in vals])
print("  全为正:", all(v > 0 for v in vals))
# 一个斜率为零的反例测度：两个原子 w1 δ_{x1} + w2 δ_{x2}，w1 x1 = w2 x2，再加一个小原子
x1, x2 = mp.mpf(1), mp.mpf(1) / 4
for eta in (mp.mpf(0), mp.mpf("0.01"), mp.mpf("-0.01")):
    atoms = [(x1, mp.mpf(1)), (x2, 4 * (1 + eta)), (mp.mpf(1) / 2, mp.mpf("0.001"))]
    mm = [sum(w * x ** k for x, w in atoms) for k in range(5)]
    # 二次首一正交多项式
    A = mp.matrix([[mm[0], mm[1]], [mm[1], mm[2]]]); c = mp.lu_solve(A, mp.matrix([-mm[2], -mm[3]]))
    slope = 1 * c[1] * mm[1] + 2 * mm[2]
    print(f"  三原子测度 (第二个权 = 4(1+{mp.nstr(eta, 3)})): ∫ x P_2' dμ = {mp.nstr(slope, 6)}")

# ---------------------------------------------------------------- (b)
print("\n(b) 统一尺度的连续子塔 l = 1..N（N = d - 1）")
def esym(vals):
    e = [mp.mpf(1)]
    for v in vals:
        e = [(e[j] if j < len(e) else 0) + (e[j - 1] * v if j >= 1 else 0) for j in range(len(e) + 1)]
    return e
def scaled_models(ls):
    N = len(ls); b = [mp.mpf(1) / l ** 2 for l in ls]
    e = esym(b)
    coeffs = [(-1) ** j * e[j] * m(N - j) for j in range(N, -1, -1)]
    out = []
    for z in mp.polyroots(coeffs, maxsteps=1000, extraprec=600):
        if abs(mp.im(z)) < mp.mpf(10) ** (-60) and mp.re(z) > 0:
            lam = mp.re(z); xs = [lam * bi for bi in b]
            out.append((lam, weights(xs)))
    return out
for N in range(2, 8):
    ls = tuple(range(1, N + 1))
    sols = scaled_models(ls)
    desc = [f"lam={mp.nstr(lam, 10)} 权的符号 {''.join('+' if w > 0 else '-' for w in ws)}" for lam, ws in sorted(sols)]
    print(f"  N={N} (d={N+1}), l={ls}: 正实根 {len(sols)} 个: " + "; ".join(desc))
print("  把最后一个能级换成更高的：")
for ls in [(1, 2, 3, 5), (1, 2, 3, 6), (1, 2, 3, 4, 6), (1, 2, 3, 4, 7), (1, 2, 3, 4, 5, 8), (1, 2, 3, 4, 5, 9)]:
    sols = [(lam, ws) for lam, ws in scaled_models(ls) if all(w > 0 for w in ws)]
    for lam, ws in sols:
        xs = [lam / mp.mpf(l) ** 2 for l in ls]
        print(f"    l={ls}: lam - 1 = {mp.nstr(lam - 1, 6)}, 权 {[mp.nstr(w, 6) for w in ws]}, 残差 {mp.nstr(residual(xs, ws, len(ls) + 1), 3)}")
    if not sols:
        print(f"    l={ls}: 没有正权解")

# ---------------------------------------------------------------- (c)
print("\n(c) 混合模型：预先指定的节点取在别处")
def preassigned(fixed, r):
    """Christoffel 做法：自由节点是 A dμ 的 r 点 Gauss 节点，A = prod (x - a_i)。"""
    s = len(fixed)
    Aasc = [mp.mpf(1)]
    for a in fixed:                                    # 乘以 (x - a)
        Aasc = [(Aasc[j - 1] if j >= 1 else 0) - a * (Aasc[j] if j < len(Aasc) else 0) for j in range(len(Aasc) + 1)]
    mA = [sum(Aasc[j] * m(k + j) for j in range(s + 1)) for k in range(2 * r)]
    H = mp.matrix(r, r); rhs = mp.matrix(r, 1)
    for i in range(r):
        for j in range(r):
            H[i, j] = mA[i + j]
        rhs[i] = -mA[i + r]
    c = mp.lu_solve(H, rhs)
    free = sorted((z for z in mp.polyroots([mp.mpf(1)] + [c[r - 1 - j] for j in range(r)], maxsteps=1000, extraprec=600)),
                  key=lambda z: -mp.re(z))
    xs = list(fixed) + free
    ws = weights(xs)
    return xs, ws
tests = [((mp.mpf(2),), 2, "区间外 a=2"), ((mp.mpf(-1),), 2, "区间外 a=-1"), ((mp.mpf(2), mp.mpf(-1)), 2, "区间外 a=2,-1"),
         ((mp.mpf(1),), 2, "端点 a=1 (Radau)"), ((mp.mpf(1), mp.mpf(0)), 2, "两个端点 a=1,0 (Lobatto)"),
         ((mp.mpf(1) / 20,), 2, "最小 Gauss 节点附近 a=1/20"), ((mp.mpf(1) / 2,), 2, "区间内 a=1/2"),
         ((mp.mpf(3) / 5,), 2, "区间内 a=3/5"), ((mp.mpf(1) / 2, mp.mpf(1) / 3), 1, "区间内 a=1/2,1/3"),
         ((mp.mpf(1) / 4, mp.mpf(1) / 9), 2, "塔节点 a=1/4,1/9")]
for fixed, r, name in tests:
    xs, ws = preassigned(fixed, r)
    N = len(xs); d = N + r
    real = all(abs(mp.im(x)) < mp.mpf(10) ** (-60) for x in xs)
    print(f"  {name}: N={N}, r={r}, d={d}; 自由节点 {[mp.nstr(x, 8) for x in xs[len(fixed):]]}")
    print(f"       权 {[mp.nstr(w, 6) for w in ws]}; 节点为实数: {real}; 权全正: {real and all(mp.re(w) > 0 for w in ws)}; 残差 {mp.nstr(residual(xs, ws, d), 3)}")
print("  N=2, r=1 的闭式：x = (m2 - a m1)/(m1 - a m0)，w_x = (m1 - a m0)^2 / L((x-a)^2)，w_a = m0 - w_x")
for a in (mp.mpf(1), mp.mpf(1) / 4, mp.mpf(1) / 2, mp.mpf("0.86"), mp.mpf("0.87"), mp.mpf(3)):
    x = (m(2) - a * m(1)) / (m(1) - a * m(0))
    q2 = m(2) - 2 * a * m(1) + a * a * m(0)
    wx = (m(1) - a * m(0)) ** 2 / q2; wa = m(0) - wx
    print(f"    a={mp.nstr(a, 4)}: x={mp.nstr(x, 8)}, w_a={mp.nstr(wa, 6)}, w_x={mp.nstr(wx, 6)}, 残差 {mp.nstr(residual([a, x], [wa, wx], 3), 3)}")

# ---------------------------------------------------------------- (d)
print("\n(d) 两条线、比值 q、四个矩：相容条件是 q 的二次方程")
z3, z5, z7, z9 = m(0), m(1), m(2), m(3)
Acoef = (z5 * z9 - z7 ** 2) * (z3 * z7 - z5 ** 2)
Bcoef = (z3 * z9 - z5 * z7) ** 2
# (1+q)^2 A - q B = 0  <=>  A q^2 + (2A - B) q + A = 0
roots = mp.polyroots([Acoef, 2 * Acoef - Bcoef, Acoef])
print("  二次方程的根:", [mp.nstr(r, 15) for r in roots])
asc = gauss_poly(2)
gx = sorted((mp.re(z) for z in mp.polyroots(asc[::-1])), reverse=True)
print("  两点 Gauss 节点之比:", mp.nstr(gx[1] / gx[0], 15), mp.nstr(gx[0] / gx[1], 15))
mp.mp.dps = 60
qv = mp.mpf(roots[0].real) if hasattr(roots[0], 'real') else roots[0]
qv = min(mp.re(r) for r in roots)
print("  较小的根是否是次数 ≤ 6、系数 ≤ 10^4 的代数数:", mp.findpoly(qv, 6, maxcoeff=10 ** 4, maxsteps=10 ** 5))
