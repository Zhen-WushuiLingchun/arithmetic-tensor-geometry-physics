# -*- coding: utf-8 -*-
"""弦谱矩逆问题的核查。

m_k = zeta(2k+3) = sum_l l^-3 (l^-2)^k,  k = 0, 1, 2, ...

(1) Virasoro–Shapiro 前向极限：扣掉无质量极点后 s^{2k} 的系数。
(2) Hankel 矩阵正定；Gauss 求积（最小自由模型）的节点和权。
(3) 命题 3：原谱塔 {l^-2} 中取 d 个节点、正权，精确匹配前 d 个矩。
(4) 命题 2 的可达性：有理节点、正权、d 个节点。
(5) 整数关系试探（一致性检查，不是证明）。
(6) 单位未知时：两个节点之比为有理数，匹配前 3 个矩。
"""
import itertools
import mpmath as mp

mp.mp.dps = 60
m = lambda k: mp.zeta(2 * k + 3)

# ---------------------------------------------------------------- (1)
print("(1) 前向极限")
def M(s, t):
    u = -s - t
    return (mp.gamma(-s) * mp.gamma(-t) * mp.gamma(-u)) / (mp.gamma(1 + s) * mp.gamma(1 + t) * mp.gamma(1 + u))
for s in (mp.mpf("0.3"), mp.mpf("0.45") + mp.mpf("0.2") * 1j):
    t = mp.mpf("1e-25")
    lhs = M(s, t) + 1 / (s * t * (-s - t))
    series = -2 * mp.nsum(lambda k: m(int(k)) * s ** (2 * int(k)), [0, mp.inf])
    poles = -mp.nsum(lambda l: (1 / (l - s) + 1 / (l + s)) / l ** 2, [1, mp.inf])
    closed = (mp.digamma(1 + s) + mp.digamma(1 - s) + 2 * mp.euler) / s ** 2
    print(f"  s={mp.nstr(s, 4)}: [M + 1/(stu)]_(t->0) = {mp.nstr(lhs, 18)}")
    print(f"       -2 Σ ζ(2k+3) s^(2k) = {mp.nstr(series, 18)};  -Σ_l l^-2 [1/(l-s)+1/(l+s)] = {mp.nstr(poles, 18)}")
    print(f"       (ψ(1+s)+ψ(1-s)+2γ)/s² = {mp.nstr(closed, 18)}")
# 留数：s -> 1 处
eps = mp.mpf("1e-12"); t = mp.mpf("1e-30")
print("  s=1 处的留数 (应为 -(1/1²)·(-1) = +1 乘以 1/(1-s) 的系数 -1):",
      mp.nstr((M(1 - eps, t) + 1 / ((1 - eps) * t * (-(1 - eps) - t))) * eps, 12), " (预期 -1)")

# ---------------------------------------------------------------- (2)
print("\n(2) Hankel 矩阵与 Gauss 求积")
for n in range(1, 8):
    Hk = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            Hk[i, j] = m(i + j)
    print(f"  det H_{n} = {mp.nstr(mp.det(Hk), 8)}", end=";" if n % 3 else "\n")
print()

def gauss(N):
    """由矩 m_0..m_{2N-1} 求 N 点 Gauss 规则：解 Hankel 方程得正交多项式，再求根和权。"""
    A = mp.matrix(N, N); b = mp.matrix(N, 1)
    for i in range(N):
        for j in range(N):
            A[i, j] = m(i + j)
        b[i] = -m(i + N)
    c = mp.lu_solve(A, b)                       # x^N + c_{N-1} x^{N-1} + ... + c_0
    coeffs = [1] + [c[N - 1 - j] for j in range(N)]
    xs = sorted(mp.polyroots(coeffs, maxsteps=500, extraprec=200), key=lambda z: -mp.re(z))
    V = mp.matrix(N, N); rhs = mp.matrix(N, 1)
    for k in range(N):
        for i in range(N):
            V[k, i] = xs[i] ** k
        rhs[k] = m(k)
    ws = mp.lu_solve(V, rhs)
    return xs, [ws[i] for i in range(N)]

for N in (1, 2, 3, 4):
    xs, ws = gauss(N)
    err = max(abs(sum(w * x ** k for x, w in zip(xs, ws)) - m(k)) for k in range(2 * N))
    print(f"  N={N}: 节点 {[mp.nstr(mp.re(x), 10) for x in xs]}")
    print(f"        权   {[mp.nstr(mp.re(w), 10) for w in ws]}   前 {2*N} 个矩的最大误差 {mp.nstr(err, 3)}")
    print(f"        对应的质量平方 1/sqrt(x): {[mp.nstr(1 / mp.sqrt(mp.re(x)), 8) for x in xs]}")
print("  N=1: 位置 ζ(5)/ζ(3) =", mp.nstr(m(1) / m(0), 15))

# ---------------------------------------------------------------- (3)
print("\n(3) 原谱塔上的 d 节点正权模型")
def tower_weights(ls):
    d = len(ls)
    V = mp.matrix(d, d); rhs = mp.matrix(d, 1)
    for k in range(d):
        for i, l in enumerate(ls):
            V[k, i] = mp.mpf(l) ** (-2 * k)
        rhs[k] = m(k)
    w = mp.lu_solve(V, rhs)
    return [w[i] for i in range(d)]
for d in range(2, 8):
    found = None; count = 0; total = 0
    L = 14 if d <= 5 else 12
    for ls in itertools.combinations(range(1, L + 1), d):
        total += 1
        w = tower_weights(ls)
        if all(x > 0 for x in w):
            count += 1
            if found is None:
                found = (ls, w)
    ls, w = found
    print(f"  d={d}: l ≤ {L} 的 {total} 个子集中有 {count} 个给出全正的权；第一个: l={ls}，权 {[mp.nstr(x, 6) for x in w]}")
# d=2: {1, l} 对每个 l>=2 都行
print("  d=2, 节点 {1, 1/4}: 权 =", [mp.nstr(x, 12) for x in tower_weights((1, 2))],
      "  (解析: w_2 = (4/3)(ζ(3)-ζ(5)), w_1 = ζ(3) - w_2)")
# 少于 d 个塔节点：最好的残差（数值上不为零）
for d in (2, 3):
    best = min(abs(mp.det(mp.matrix([[mp.mpf(l) ** (-2 * k) for l in ls] + [m(k)] for k in range(d)])))
               for ls in itertools.combinations(range(1, 40), d - 1))
    print(f"  d={d}: 用 {d-1} 个塔节点 (l<40) 时相容性行列式的最小绝对值 = {mp.nstr(best, 6)} (不为零)")

# ---------------------------------------------------------------- (4)
print("\n(4) 有理节点、正权、d 个节点")
for d in (3, 4, 5):
    xs, _ = gauss(d)
    q = [mp.mpf(int(mp.nint(mp.re(x) * 1000))) / 1000 for x in xs]
    V = mp.matrix(d, d); rhs = mp.matrix(d, 1)
    for k in range(d):
        for i in range(d):
            V[k, i] = q[i] ** k
        rhs[k] = m(k)
    w = mp.lu_solve(V, rhs)
    print(f"  d={d}: 有理节点 {[mp.nstr(x, 4) for x in q]}，权 {[mp.nstr(w[i], 6) for i in range(d)]}，全正: {all(w[i] > 0 for i in range(d))}")

# ---------------------------------------------------------------- (5)
print("\n(5) 整数关系试探")
vals = [m(k) for k in range(5)]
print("  ζ(3),ζ(5),ζ(7),ζ(9),ζ(11) 的整数线性关系 (|系数| ≤ 10^6):", mp.pslq(vals, maxcoeff=10 ** 6, maxsteps=10 ** 6))
x = m(1) / m(0); cf = []
y = x
for _ in range(25):
    a = int(mp.floor(y)); cf.append(a); y = 1 / (y - a)
print("  ζ(5)/ζ(3) 的连分数前 25 项:", cf)
xs, ws = gauss(2)
print("  N=2 的节点与 1 的整数关系 (|系数| ≤ 10^6):", mp.pslq([1, mp.re(xs[0]), mp.re(xs[1])], maxcoeff=10 ** 6, maxsteps=10 ** 6))

# ---------------------------------------------------------------- (6)
print("\n(6) 质量单位未知：节点之比为有理数")
# 两个节点 x1, x2 = q x1，匹配 m_0, m_1, m_2：消元得 x1 的二次方程
for qv in (mp.mpf(1) / 4, mp.mpf(1) / 9, mp.mpf(1) / 2):
    # w1 + w2 = m0; x1 (w1 + q w2) = m1; x1^2 (w1 + q^2 w2) = m2
    # 设 w2 = a, w1 = m0 - a: x1 (m0 - (1-q) a) = m1; x1^2 (m0 - (1-q^2) a) = m2
    f = lambda x1: x1 ** 2 * (m(0) - (1 + qv) * (m(0) - m(1) / x1)) - m(2)
    try:
        x1 = mp.findroot(f, mp.mpf("0.98"))
        a = (m(0) - m(1) / x1) / (1 - qv)
        w1, w2 = m(0) - a, a
        ok = max(abs(w1 * x1 ** k + w2 * (qv * x1) ** k - m(k)) for k in range(3))
        print(f"  比值 q={mp.nstr(qv, 4)}: x1={mp.nstr(x1, 12)}, 权=({mp.nstr(w1, 8)}, {mp.nstr(w2, 8)}), 误差 {mp.nstr(ok, 3)}")
    except Exception as ex:
        print(f"  比值 q={mp.nstr(qv, 4)}: 没有找到实根 ({type(ex).__name__})")
