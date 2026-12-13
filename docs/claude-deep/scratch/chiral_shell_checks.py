# -*- coding: utf-8 -*-
"""手征能层：第一阶段（独立推导）的数值核查。

A. Heisenberg 顶点算子代数（c = 1）：最高极点系数 B(a,b) = a_(h_a+h_b-1) b 的真空分量。
   用 Wick 定理（两点函数，积和式）算一遍；用公式 B(a,b) = (-1)^{h_a} <e^{L_-1} e^{L_1} θ a, b> 算一遍；比较。
   再核对截断到权 1..H 的矩阵可逆，以及"下三角乘上三角"的分解。
B. Virasoro 场在任意模上的最高极点：sum_j (-1)^j C(3,j) [L_{m-j}, L_{n+j}] = (c/2) δ_{m+n,0}。
C. 配分函数不等式 (T)：ln Z_M(β) ≥ cosθ ln Z_V(β/cosθ) + sinθ ln Z_M(β/sinθ)。
   例子：费米子、Ising 三个模、Heisenberg、Virasoro 真空、A1 与 E8 格、两能级玩具；以及减去 c/24 的版本。
D. 熵形式（含移位 ξ）：S(x) = inf_β [βx + ln Z(β)]，检查速率区域条件。
E. sup_β β ln Z_V(β) 是否等于高温极限 π² c/6。
F. 有限形式：log2 D(2H) 与 √2 log2 D(H) 的比较（费米子、Heisenberg）。
"""
import itertools, math
from fractions import Fraction
import numpy as np
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(13)

# ============================================================ A
print("A. Heisenberg：最高极点系数矩阵")

def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest

def add(d, key, val):
    if val != 0:
        d[key] = d.get(key, 0) + val
        if d[key] == 0:
            del d[key]

def ann(n, state):
    """a_n (n ≥ 1) 作用：[a_n, a_-n] = n。"""
    out = {}
    for lam, c in state.items():
        m = lam.count(n)
        if m:
            l = list(lam); l.remove(n)
            add(out, tuple(l), c * n * m)
    return out

def cre(n, state):
    out = {}
    for lam, c in state.items():
        add(out, tuple(sorted(lam + (n,), reverse=True)), c)
    return out

def Lm1(state, kmax):
    out = {}
    for k in range(1, kmax + 1):
        for key, v in cre(k + 1, ann(k, state)).items():
            add(out, key, v)
    return out

def L1(state, kmax):
    out = {}
    for k in range(1, kmax + 1):
        for key, v in cre(k, ann(k + 1, state)).items():
            add(out, key, v)
    return out

def norm2(lam):
    r = 1
    for n in set(lam):
        m = lam.count(n)
        r *= n ** m * math.factorial(m)
    return r

def exp_op(op, state, kmax, nmax):
    out = dict(state); term = dict(state)
    for k in range(1, nmax + 1):
        term = {key: Fraction(v, k) for key, v in op(term, kmax).items()}
        if not term:
            break
        for key, v in term.items():
            add(out, key, v)
    return out

def perm(M):
    n = len(M)
    if n == 0:
        return 1
    return sum(math.prod(M[i][s[i]] for i in range(n)) for s in itertools.permutations(range(n)))

def B_wick(lam, mu):
    if len(lam) != len(mu):
        return 0
    K = [[(-1) ** (p - 1) * p * math.comb(p + q - 1, q - 1) for q in mu] for p in lam]   # 两点核 (−1)^{n-1} n C(n+m-1, m-1) = (−1)^{n-1} (n+m-1)!/((n-1)!(m-1)!)
    return perm(K)

def B_formula(lam, mu, H):
    st = {lam: Fraction((-1) ** len(lam))}               # θ
    st = exp_op(L1, st, H, H)
    st = exp_op(Lm1, st, H, H)
    return (-1) ** sum(lam) * st.get(mu, 0) * norm2(mu)

H = 7
basis = [lam for h in range(1, H + 1) for lam in partitions(h)]
worst = 0; cnt = 0
Bmat = np.zeros((len(basis), len(basis)))
for i, lam in enumerate(basis):
    for j, mu in enumerate(basis):
        bw = B_wick(lam, mu); bf = B_formula(lam, mu, H)
        worst = max(worst, abs(bw - bf)); cnt += 1
        Bmat[i, j] = bw
print(f"  权 1..{H} 的全部态（{len(basis)} 个，含全部后裔），共 {cnt} 对：Wick 两点函数与公式之差的最大值 {worst}")
for h in range(1, H + 1):
    idx = [i for i, lam in enumerate(basis) if sum(lam) <= h]
    sub = Bmat[np.ix_(idx, idx)]
    sign, logdet = np.linalg.slogdet(sub)
    print(f"    截到权 ≤ {h}：{len(idx)} 阶，行列式符号 {int(sign)}，log10|det| = {logdet / math.log(10):.2f}，条件数 {np.linalg.cond(sub):.1e}")
# 只留权恰为 h 的方块（对角块）总可逆；但不同权之间有非零元
offdiag = max(abs(Bmat[i, j]) for i, l in enumerate(basis) for j, m in enumerate(basis) if sum(l) != sum(m))
print(f"  不同权之间的最大矩阵元 {offdiag:.0f}（所以不能只看等权的块）")
# 例：ω = a_-1² 1 / 2 与 L_-1 ω = a_-2 a_-1 1
print("  例：B(ω, L_-1 ω)，ω = a_-1²/2：", Fraction(B_wick((1, 1), (2, 1)), 2), "（预期 2c = 2）；B(ω, ω) =", Fraction(B_wick((1, 1), (1, 1)), 4), "（预期 c/2 = 1/2）")

# ============================================================ B
print("\nB. Virasoro 场在任意模上")
def vir_top(m, n, c, L0val=None):
    # sum_j (-1)^j C(3,j) [L_{m-j}, L_{n+j}]，返回 (L_{m+n} 的系数, 中心项)
    coefL = sum((-1) ** j * math.comb(3, j) * ((m - j) - (n + j)) for j in range(4))
    cent = sum((-1) ** j * math.comb(3, j) * Fraction(c) / 12 * ((m - j) ** 3 - (m - j)) * (1 if m + n == 0 else 0) for j in range(4))
    return coefL, cent
ok = all(vir_top(m, -m, 7)[0] == 0 and vir_top(m, -m, 7)[1] == Fraction(7, 2) for m in range(-9, 10)) and all(vir_top(m, n, 7) == (0, 0) for m in range(-5, 6) for n in range(-5, 6) if m + n != 0)
print(f"  sum_j (-1)^j C(3,j) [L_(m-j), L_(n+j)] = (c/2) δ_(m+n,0)，与最低权 Δ 无关: {ok}")

# ============================================================ 配分函数
def lnZ_fermion(b):              # 全 Fock 空间（NS）
    r = np.arange(0, int(60 / b) + 5); return float(np.sum(np.log1p(np.exp(-b * (r + 0.5)))))
def lnZ_fermion_minus(b):
    r = np.arange(0, int(60 / b) + 5); return float(np.sum(np.log1p(-np.exp(-b * (r + 0.5)))))
def lnZ_ising0(b):               # L(1/2,0)
    p, m = lnZ_fermion(b), lnZ_fermion_minus(b)
    return p + math.log1p(math.exp(m - p)) - math.log(2)
def lnZ_ising12(b):              # L(1/2,1/2)，能量从 1/2 起算
    p, m = lnZ_fermion(b), lnZ_fermion_minus(b)
    d = -math.expm1(m - p)
    if d <= 0.0:                 # e^{-β/2} 已下溢：Z → 1
        return 0.0
    return p + math.log(d) - math.log(2) + b / 2
def lnZ_ising116(b):             # L(1/2,1/16)
    n = np.arange(1, int(60 / b) + 5); return float(np.sum(np.log1p(np.exp(-b * n))))
def lnZ_heis(b):
    n = np.arange(1, int(60 / b) + 5); return float(-np.sum(np.log1p(-np.exp(-b * n))))
def lnZ_vir(b):                  # Virasoro 真空模，c ≥ 1
    n = np.arange(2, int(60 / b) + 5); return float(-np.sum(np.log1p(-np.exp(-b * n))))
def lnZ_A1(b):                   # 格 √2 Z
    n = np.arange(-int(math.sqrt(60 / b)) - 3, int(math.sqrt(60 / b)) + 4)
    return lnZ_heis(b) + math.log(float(np.sum(np.exp(-b * n * n))))
_sig3 = None
def lnZ_E8(b):
    global _sig3
    N = int(60 / b) + 5
    if _sig3 is None or len(_sig3) <= N:
        M = max(N + 1, 4000)
        s = np.zeros(M + 1)
        for d in range(1, M + 1):
            s[d::d] += float(d) ** 3
        _sig3 = s
    n = np.arange(1, N + 1)
    theta = 1 + 240 * float(np.sum(_sig3[1:N + 1] * np.exp(-b * n)))
    return 8 * lnZ_heis(b) + math.log(theta)
def lnZ_toy(b):
    return math.log1p(math.exp(-b))

# ============================================================ C
print("\nC. 不等式 (T)：Ψ_M(T) ≥ Ψ_V(T cosθ) + Ψ_M(T sinθ)，Ψ = T ln Z；下面报告 min 差值 及其位置")
betas = np.exp(np.linspace(math.log(0.03), math.log(40), 70))
thetas = np.linspace(0.02, math.pi / 2 - 0.02, 61)
def scan(fV, fM, shiftV=0.0, shiftM=0.0):
    """返回 min over (β,θ) 的 [Ψ_M(T) - Ψ_V(T1) - Ψ_M(T2)]，Ψ 里可加常数（能量零点移动）。"""
    best = (np.inf, None, None)
    for b in betas:
        fm = fM(b) / b + shiftM
        for th in thetas:
            c, s = math.cos(th), math.sin(th)
            val = fm - (fV(b / c) * c / b + shiftV) - (fM(b / s) * s / b + shiftM)
            if val < best[0]:
                best = (val, b, th)
    return best
cases = [("费米子 Fock 空间，V = M（超代数）", lnZ_fermion, lnZ_fermion, 0.5),
         ("V = L(1/2,0)，M = V", lnZ_ising0, lnZ_ising0, 0.5),
         ("V = L(1/2,0)，M = L(1/2,1/2)", lnZ_ising0, lnZ_ising12, 0.5),
         ("V = L(1/2,0)，M = L(1/2,1/16)", lnZ_ising0, lnZ_ising116, 0.5),
         ("V = L(1/2,0)，M = 费米子 Fock 空间", lnZ_ising0, lnZ_fermion, 0.5),
         ("Heisenberg，V = M", lnZ_heis, lnZ_heis, 1.0),
         ("Virasoro 真空模（c ≥ 1），V = M", lnZ_vir, lnZ_vir, 1.0),
         ("V = Virasoro（c = 1），M = Heisenberg", lnZ_vir, lnZ_heis, 1.0),
         ("A1 格，V = M", lnZ_A1, lnZ_A1, 1.0),
         ("E8 格，V = M", lnZ_E8, lnZ_E8, 8.0),
         ("两能级玩具 Z = 1 + e^-β，V = M", lnZ_toy, lnZ_toy, None)]
for name, fV, fM, c in cases:
    v, b, th = scan(fV, fM)
    line = f"  {name}: min = {v:+.6f}（β = {b:.3f}, θ = {th:.3f}）"
    if c is not None:
        v2, b2, th2 = scan(fV, fM, shiftV=c / 24, shiftM=c / 24)
        line += f"；若两边都用特征标的零点（Ψ 加 c/24）: min = {v2:+.6f}（β = {b2:.3f}）"
    print(line)
# 高温处的差值：预期 (T1 + T2 - T)|ln S_00| + (T - T2) ln d_M + c/24
print("  高温处的差值（β = 0.05, θ = π/4）与预期 (T1+T2-T)|ln S00| + (T-T2) ln d_M + c/24：")
b = 0.05; th = math.pi / 4; T = 1 / b; T1 = T * math.cos(th); T2 = T * math.sin(th)
for name, fV, fM, c, S00, dM in [("费米子 Fock（超代数）", lnZ_fermion, lnZ_fermion, 0.5, 1.0, 1.0), ("V = M = L(1/2,0)", lnZ_ising0, lnZ_ising0, 0.5, 0.5, 1.0), ("M = L(1/2,1/16)", lnZ_ising0, lnZ_ising116, 0.5, 0.5, math.sqrt(2)),
                                 ("M = L(1/2,1/2)", lnZ_ising0, lnZ_ising12, 0.5, 0.5, 1.0), ("E8 格", lnZ_E8, lnZ_E8, 8.0, 1.0, 1.0)]:
    val = fM(b) / b - fV(b / math.cos(th)) * math.cos(th) / b - fM(b / math.sin(th)) * math.sin(th) / b
    pred = (T1 + T2 - T) * abs(math.log(S00)) + (T - T2) * math.log(dM) + c / 24
    print(f"    {name}: 数值 {val:.6f}，预期 {pred:.6f}")
# 玩具的失败区域
bad = [(b, th) for b in betas for th in thetas if lnZ_toy(b) < math.cos(th) * lnZ_toy(b / math.cos(th)) + math.sin(th) * lnZ_toy(b / math.sin(th)) - 1e-12]
print(f"  玩具在网格上不满足 (T) 的点占 {len(bad) / (len(betas) * len(thetas)):.1%}；θ = π/4 时失败的 β 范围 ≤ {max(b for b, th in bad if abs(th - math.pi / 4) < 0.03):.3f}")

# ============================================================ D
print("\nD. 熵形式（含移位 ξ）")
def entropy(f, x):
    if x <= 0:
        return 0.0 if x == 0 else -np.inf
    res = minimize_scalar(lambda lb: math.exp(lb) * x + f(math.exp(lb)), bounds=(math.log(1e-3), math.log(200)), method='bounded', options=dict(xatol=1e-10))
    return res.fun
def region_gap(fV, fM, h, e, xi, S0M=0.0):
    tau = entropy(fV, h); ups = max(entropy(fM, e), S0M)
    sp = entropy(fM, e + h + xi); sm = entropy(fM, e + h - xi) if e + h - xi >= 0 else -np.inf
    sm_ = max(sm, 0.0) if sm > -np.inf else 0.0
    g1 = max(sp, sm_) - (tau + ups)
    g2 = sp * sp + sm_ * sm_ - 2 * (tau * tau + ups * ups)
    return max(g1 / (tau + ups), g2 / (2 * (tau * tau + ups * ups)))      # ≥ 0 表示在允许区域内（相对量）
for name, fV, fM in [("V = M = L(1/2,0)", lnZ_ising0, lnZ_ising0), ("V = L(1/2,0), M = Fock", lnZ_ising0, lnZ_fermion), ("Heisenberg", lnZ_heis, lnZ_heis),
                     ("E8 格", lnZ_E8, lnZ_E8), ("玩具", lnZ_toy, lnZ_toy)]:
    worst = np.inf; arg = None
    for _ in range(3000):
        h = math.exp(rng.uniform(math.log(0.3), math.log(300))); e = math.exp(rng.uniform(math.log(0.3), math.log(300)))
        if name == "玩具":
            h = rng.uniform(0.05, 0.5); e = rng.uniform(0.05, 0.5)
        xi = rng.uniform(0, e + h)
        g = region_gap(fV, fM, h, e, xi)
        if g < worst:
            worst = g; arg = (h, e, xi)
    print(f"  {name}: 3000 组随机 (h, e, ξ) 上相对余量的最小值 {worst:+.5f}（位置 h={arg[0]:.2f}, e={arg[1]:.2f}, ξ={arg[2]:.2f}）")

# ============================================================ E
print("\nE. β ln Z_V(β) 的上确界与高温极限 π² c/6")
for name, f, c in [("L(1/2,0)", lnZ_ising0, 0.5), ("费米子 Fock", lnZ_fermion, 0.5), ("Heisenberg", lnZ_heis, 1.0), ("Virasoro c≥1", lnZ_vir, 1.0), ("A1 格", lnZ_A1, 1.0), ("E8 格", lnZ_E8, 8.0)]:
    bs = np.exp(np.linspace(math.log(0.01), math.log(50), 400))
    vals = np.array([b * f(b) for b in bs])
    A = math.pi ** 2 * c / 6
    print(f"  {name}: sup = {vals.max():.6f}（在 β = {bs[vals.argmax()]:.3f}），β = 0.01 处 {vals[0]:.6f}，π²c/6 = {A:.6f}，max(β ln Z - A) = {np.max(vals - A):+.2e}")

# ============================================================ F
print("\nF. 有限形式：log2 D(2H) 与 √2·log2(D(H) - 1) - 2^(5/4) sqrt(log2 D(H)) - log2(2H²)")
def cum_counts(gen_weights, Hmax, fermionic=False, scale=1):
    b = [0] * (Hmax * scale + 1); b[0] = 1
    for q in gen_weights:
        if fermionic:
            for j in range(Hmax * scale, q - 1, -1):
                b[j] += b[j - q]
        else:
            for j in range(q, Hmax * scale + 1):
                b[j] += b[j - q]
    cum = []; s = 0
    for j in range(Hmax * scale + 1):
        s += b[j]
        if j % scale == 0:
            cum.append(s)
    return cum
Hmax = 4096
Dh = cum_counts(range(1, Hmax + 1), Hmax)                                  # Heisenberg
Df = cum_counts(range(1, 2 * Hmax + 1, 2), Hmax, fermionic=True, scale=2)  # 费米子，能量加倍后模式为奇数
for name, D in [("Heisenberg", Dh), ("费米子 Fock", Df)]:
    rows = []
    for Hh in (16, 64, 256, 1024, 2048):
        l1 = math.log2(D[Hh]); l2 = math.log2(D[2 * Hh])
        rhs = math.sqrt(2) * math.log2(D[Hh] - 1) - 2 ** 1.25 * math.sqrt(l1) - math.log2(2 * Hh * Hh)
        rows.append(f"H={Hh}: {l2:.1f} ≥ {rhs:.1f}，log2D(2H)/log2D(H) = {l2 / l1:.4f}")
    print(f"  {name}: " + "； ".join(rows))
