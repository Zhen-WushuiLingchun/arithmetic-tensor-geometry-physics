# -*- coding: utf-8 -*-
"""弦谱矩问题三条推论的数值实例（d ≤ 6）。

m_k = zeta(2k+3)。模型：节点 x_i、权 w_i，sum_i w_i x_i^k = m_k (k < d)。

(1) 混合模型：N 条线，r 条位置自由，其余取有理数，N + r = d。
(2) 统一尺度的子塔：节点 lam / l_i^2，N = d - 1 条线。
(3) 原塔、正权：把尾和分配到前 d 个节点，再做 Carathéodory 消元。
"""
import itertools
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 60
m = lambda k: mp.zeta(2 * k + 3)

def gauss(N):
    A = mp.matrix(N, N); b = mp.matrix(N, 1)
    for i in range(N):
        for j in range(N):
            A[i, j] = m(i + j)
        b[i] = -m(i + N)
    c = mp.lu_solve(A, b)
    coeffs = [mp.mpf(1)] + [c[N - 1 - j] for j in range(N)]       # 首一，降幂
    xs = sorted((mp.re(z) for z in mp.polyroots(coeffs, maxsteps=500, extraprec=300)), reverse=True)
    return xs, weights(xs), coeffs

def weights(xs):
    N = len(xs)
    V = mp.matrix(N, N); rhs = mp.matrix(N, 1)
    for k in range(N):
        for i in range(N):
            V[k, i] = xs[i] ** k
        rhs[k] = m(k)
    w = mp.lu_solve(V, rhs)
    return [w[i] for i in range(N)]

def residual(xs, ws, d):
    return max(abs(sum(w * x ** k for x, w in zip(xs, ws)) - m(k)) for k in range(d))

# ---------------------------------------------------------------- (1)
print("(1) 混合模型：N 条线，r 条自由，N - r 条取有理位置，匹配前 d = N + r 个矩")
def mixed(N, r, fixed_vals=None, denom=None):
    gx, gw, _ = gauss(N)
    nf = N - r
    if fixed_vals is None:
        fixed_vals = [mp.mpf(Fraction(float(x)).limit_denominator(denom).numerator) /
                      Fraction(float(x)).limit_denominator(denom).denominator for x in gx[:nf]]
    fixed_vals = [mp.mpf(v) for v in fixed_vals]
    d = N + r
    def F(*u):
        ws = u[:N]; free = u[N:]
        xs = list(fixed_vals) + list(free)
        return [sum(w * x ** k for x, w in zip(xs, ws)) - m(k) for k in range(d)]
    u0 = list(gw) + list(gx[nf:])
    sol = mp.findroot(F, u0, tol=mp.mpf(10) ** (-50), maxsteps=200)
    ws = [sol[i] for i in range(N)]; free = [sol[N + i] for i in range(r)]
    xs = list(fixed_vals) + free
    # 合流 Vandermonde（Jacobian）的行列式
    J = mp.matrix(d, d)
    for k in range(d):
        for i in range(N):
            J[k, i] = xs[i] ** k
        for j in range(r):
            x = xs[nf + j]
            J[k, N + j] = ws[nf + j] * (k * x ** (k - 1) if k > 0 else 0)
    return xs, ws, residual(xs, ws, d), mp.det(J), nf

cases = [(2, 1, [1]), (3, 1, [1, mp.mpf(1) / 4]), (3, 2, [1]), (4, 1, [1, mp.mpf(1) / 4, mp.mpf(1) / 10]),
         (4, 2, [1, mp.mpf(1) / 4]), (5, 1, [1, mp.mpf(1) / 4, mp.mpf(11) / 100, mp.mpf(1) / 20]), (4, 1, None), (5, 1, None)]
for N, r, fv in cases:
    try:
        xs, ws, res, detJ, nf = mixed(N, r, fv, denom=60)
        pos = all(w > 0 for w in ws); inside = all(0 < x <= 1 for x in xs)
        print(f"  N={N}, r={r}, d={N+r}: 固定节点 {[mp.nstr(x, 6) for x in xs[:nf]]}, 自由节点 {[mp.nstr(x, 10) for x in xs[nf:]]}")
        print(f"       权 {[mp.nstr(w, 8) for w in ws]}  全正: {pos}  节点在 (0,1]: {inside}  残差 {mp.nstr(res, 3)}  det J = {mp.nstr(detJ, 4)}")
    except Exception as ex:
        print(f"  N={N}, r={r}: 求解失败 ({type(ex).__name__}: {ex})")

# ---------------------------------------------------------------- (2)
print("\n(2) 统一尺度的子塔：节点 lam / l_i^2，N = d - 1 条线，匹配前 d 个矩")
def esym(vals):
    e = [mp.mpf(1)]
    for v in vals:
        e = [(e[j] if j < len(e) else 0) + (e[j - 1] * v if j >= 1 else 0) for j in range(len(e) + 1)]
    return e
def scaled_models(ls):
    """返回所有 (lam, xs, ws)：g(lam) = sum_j (-lam)^j e_j(b) m_{N-j} = 0 的正实根。"""
    N = len(ls); b = [mp.mpf(1) / l ** 2 for l in ls]
    e = esym(b)
    coeffs = [(-1) ** j * e[j] * m(N - j) for j in range(N, -1, -1)]     # lam 的降幂
    out = []
    for z in mp.polyroots(coeffs, maxsteps=500, extraprec=300):
        if abs(mp.im(z)) < mp.mpf(10) ** (-40) and mp.re(z) > 0:
            lam = mp.re(z); xs = [lam * bi for bi in b]
            out.append((lam, xs, weights(xs)))
    return out
print("  d=2: 一条线，lam / l^2 = ζ(5)/ζ(3)，对任何 l 成立；l=1 时 lam =", mp.nstr(m(1) / m(0), 12))
for d in (3, 4, 5, 6):
    N = d - 1; L = 12 if d <= 5 else 11
    found = []
    for ls in itertools.combinations(range(1, L + 1), N):
        for lam, xs, ws in scaled_models(ls):
            if all(w > 0 for w in ws):
                found.append((ls, lam, xs, ws))
    ls, lam, xs, ws = found[0]
    print(f"  d={d}: l ≤ {L} 的子塔里有 {len(found)} 个正权解；第一个: l={ls}, lam={mp.nstr(lam, 12)}")
    print(f"       节点 {[mp.nstr(x, 8) for x in xs]}  权 {[mp.nstr(w, 6) for w in ws]}  前 {d} 个矩的残差 {mp.nstr(residual(xs, ws, d), 3)}")
# 按 Codex 的构造走一遍（d=5, N=4）：Gauss 根 -> (M/l_i)^2 逼近 -> 解 lam
print("  按构造走一遍：")
for N in (2, 3, 4, 5):
    gx, gw, pc = gauss(N)
    # ∫ x P_N'(x) dμ = sum_j j * coeff_j * m_j
    asc = pc[::-1]
    slope = sum(j * asc[j] * m(j) for j in range(1, N + 1))
    Mv = 40
    ls = tuple(int(mp.nint(Mv / mp.sqrt(x))) for x in gx)
    sols = [s for s in scaled_models(ls) if abs(s[0] / Mv ** 2 - 1) < 0.2]
    lam, xs, ws = min(sols, key=lambda s: abs(s[0] - Mv ** 2))
    print(f"    N={N} (d={N+1}): ∫xP_N' dμ = {mp.nstr(slope, 6)};  M={Mv}, l={ls}, lam/M² = {mp.nstr(lam / Mv ** 2, 10)}, "
          f"权全正: {all(w > 0 for w in ws)}, 残差 {mp.nstr(residual(xs, ws, N + 1), 3)}")

# ---------------------------------------------------------------- (3)
print("\n(3) 原塔、正权：尾和分配 + Carathéodory 消元")
def tail_patch(d, L):
    V = mp.matrix(d, d)
    for k in range(d):
        for i in range(d):
            V[k, i] = mp.mpf(i + 1) ** (-2 * k)
    tail = mp.matrix(d, 1)
    for k in range(d):
        tail[k] = m(k) - sum(mp.mpf(l) ** (-3 - 2 * k) for l in range(1, L + 1))
    eps = mp.lu_solve(V, tail)
    return [eps[i] for i in range(d)]
def caratheodory(d, support, wts):
    support = list(support); wts = list(wts)
    while len(support) > d:
        # 取前 d+1 个节点的线性关系：c_i = 1 / prod_{j != i} (x_i - x_j)
        idx = list(range(d + 1))
        xs = [mp.mpf(support[i]) ** (-2) for i in idx]
        c = [1 / mp.fprod(xs[i] - xs[j] for j in idx if j != i) for i in idx]
        tmin, imin = min((wts[i] / c[i], i) for i in idx if c[i] > 0)
        for i in idx:
            wts[i] -= tmin * c[i]
        del support[imin]; del wts[imin]
    return support, wts
for d in (2, 3, 4, 5, 6):
    L = d + 1
    while True:
        eps = tail_patch(d, L)
        if all(mp.mpf(i + 1) ** (-3) + eps[i] > 0 for i in range(d)):
            break
        L += 1
    wts = [mp.mpf(l) ** (-3) + (eps[l - 1] if l <= d else 0) for l in range(1, L + 1)]
    xs = [mp.mpf(l) ** (-2) for l in range(1, L + 1)]
    res0 = residual(xs, wts, d)
    sup, w = caratheodory(d, range(1, L + 1), wts)
    res1 = residual([mp.mpf(l) ** (-2) for l in sup], w, d)
    print(f"  d={d}: 尾和可并入前 d 个节点的最小 L = {L}（修正量 {[mp.nstr(e, 3) for e in eps]}），有限支撑残差 {mp.nstr(res0, 3)}")
    print(f"       消元后 l={tuple(sup)}, 权 {[mp.nstr(x, 6) for x in w]}, 全正: {all(x > 0 for x in w)}, 残差 {mp.nstr(res1, 3)}")
