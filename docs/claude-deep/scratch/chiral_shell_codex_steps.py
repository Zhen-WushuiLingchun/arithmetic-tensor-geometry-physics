# -*- coding: utf-8 -*-
"""手征能层：第二阶段，逐条核对 notes/chiral-shell.md（提交 52cabaa）里的式子。

P. 第二节：G(a,b) 的公式与例子 G(L_-1 v, L_-1 v) = 6；等权方块定号。
Q. 候选推论 B：f(a) + f(b) ≥ 4 f(sqrt(a²+b²)/2)。各例子；特征标零点的版本；玩具。
   以及它的熵形式 s(2h+ξ)² + s(2h-ξ)² ≥ 4 s(h)²。
R. 第三节：δ 的选取；Gibbs 变分式 sup_p [x H(p) - m(p)] = x ln Z(1/x)。
S. 第四节：式 (3)、(4) 的代数；常数；在真实数据上的检验；64 份张量幂的夹逼（用 3 份、4 份代替核对）。
T. 截断有限层的误报：把 Heisenberg 截到 N 层后 A、B 在哪里开始失败。
U. A 与 B 互不蕴含的函数例子。
V. 不用几何的粗界 + 张量幂能否自己起步（对 C 的另一个证明）。
"""
import math, io, contextlib, os, importlib.util, itertools
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(here, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod
cs = load("chiral_shell_checks")
ex = load("chiral_shell_examples")
mm = load("chiral_shell_minimal")
rng = np.random.default_rng(52)

# ------------------------------------------------------------ P
print("P. 第二节的 G")
def G(l, m):      # G(a,b) = B(Θa, b)，Heisenberg 单项式上 Θ = (-1)^{长度}
    return (-1) ** len(l) * cs.B_wick(l, m)
print("  v = a_-1 1（权一，L_1 v = 0，|v| = 1），a = L_-1 v = a_-2 1：G(a,a) =", G((2,), (2,)), "（札记：2 + 4 = 6）")
# 公式 (-1)^h sum_i <L_1^i a, L_1^i b>/(i!)²
def L1pow_norm(lam, mu, i, kmax=12):
    va = {lam: 1}; vb = {mu: 1}
    for _ in range(i):
        va = cs.L1(va, kmax); vb = cs.L1(vb, kmax)
    return sum(c * vb.get(k, 0) * cs.norm2(k) for k, c in va.items())
worst = 0
for h in range(1, 8):
    bas = list(cs.partitions(h))
    for l in bas:
        for m in bas:
            rhs = (-1) ** h * sum(L1pow_norm(l, m, i) / math.factorial(i) ** 2 for i in range(h + 1))
            worst = max(worst, abs(G(l, m) - rhs))
print(f"  权 1..7 的等权方块：最高极点系数与 (-1)^h Σ_i <L_1^i a, L_1^i b>/(i!)² 之差的最大值 {worst}")

# ------------------------------------------------------------ Q
print("\nQ. 候选推论 B：f(a) + f(b) - 4 f(sqrt(a²+b²)/2) 的最小值（a, b ∈ [1/40, 1/0.03] 的 60 × 60 对数网格）")
Ts = np.exp(np.linspace(math.log(1 / 40), math.log(1 / 0.03), 60))
def fT(lnZ, T, shift=0.0):
    return T * lnZ(1.0 / T) + shift
def scanB(lnZ, shift=0.0):
    best = (np.inf, None, None); rel = np.inf
    fv = {T: fT(lnZ, T, shift) for T in Ts}
    for a in Ts:
        for b in Ts:
            m = math.sqrt(a * a + b * b) / 2
            val = fv[a] + fv[b] - 4 * fT(lnZ, m, shift)
            if val < best[0]:
                best = (val, a, b)
            if fv[a] + fv[b] > 1e-9:
                rel = min(rel, val / (fv[a] + fv[b]))
    return best, rel
cases = [("费米子 Fock（超代数）", cs.lnZ_fermion, 0.5), ("L(1/2,0)", cs.lnZ_ising0, 0.5), ("Heisenberg", cs.lnZ_heis, 1.0), ("Virasoro c≥1", cs.lnZ_vir, 1.0),
         ("A1 格", cs.lnZ_A1, 1.0), ("E8 格", cs.lnZ_E8, 8.0), ("月光模", ex.lnZ_monster, 24.0)]
for (p, pp) in [(4, 5), (5, 6), (2, 5), (3, 5), (2, 7)]:
    cases.append((f"极小模型 ({p},{pp}) 真空", mm.lnZ_minimal(p, pp, 1, 1), 1 - 6 * (p - pp) ** 2 / (p * pp)))
for name, f, c in cases:
    (v, a, b), rel = scanB(f)
    (v2, a2, b2), _ = scanB(f, shift=c / 24)
    hi = fT(f, 20.0) + fT(f, 10.0) - 4 * fT(f, math.sqrt(500) / 2)
    print(f"  {name}: min = {v:+.2e}（a = {a:.3f}, b = {b:.3f}），最小相对余量 {rel:+.2e}；a = 20, b = 10 处余量 {hi:.4f}；用特征标零点时 min = {v2:+.4f}（-c/12 = {-c / 12:+.4f}）")
(v, a, b), rel = scanB(cs.lnZ_toy)
bad = sum(1 for a in Ts for b in Ts if fT(cs.lnZ_toy, a) + fT(cs.lnZ_toy, b) < 4 * fT(cs.lnZ_toy, math.sqrt(a * a + b * b) / 2) - 1e-12)
# a = b 时玩具从哪个温度起失败
lo, hi_ = 0.05, 50.0
g = lambda T: 2 * fT(cs.lnZ_toy, T) - 4 * fT(cs.lnZ_toy, T / math.sqrt(2))
for _ in range(80):
    mid = math.sqrt(lo * hi_)
    if g(mid) >= 0:
        lo = mid
    else:
        hi_ = mid
print(f"  两能级玩具: min = {v:+.3f}（a = {a:.2f}, b = {b:.2f}）；网格上失败 {bad / len(Ts) ** 2:.1%}；a = b 时自 T ≈ {lo:.3f}（β ≈ {1 / lo:.3f}）起失败")
# 有理情形高温余量的预期：(2 sqrt(a²+b²) - a - b)|ln S00| + c/12
a, b = 20.0, 10.0
for name, f, c, S00 in [("L(1/2,0)", cs.lnZ_ising0, 0.5, 0.5), ("E8 格", cs.lnZ_E8, 8.0, 1.0), ("月光模", ex.lnZ_monster, 24.0, 1.0), ("费米子 Fock", cs.lnZ_fermion, 0.5, 1.0)]:
    val = fT(f, a) + fT(f, b) - 4 * fT(f, math.sqrt(a * a + b * b) / 2)
    pred = (2 * math.sqrt(a * a + b * b) - a - b) * abs(math.log(S00)) + c / 12
    print(f"    高温余量 {name}: 数值 {val:.6f}，预期 (2√(a²+b²) - a - b)|ln S00| + c/12 = {pred:.6f}")
print("  B 的熵形式 s(2h+ξ)² + s(2h-ξ)² - 4 s(h)²（随机 2000 组 h ∈ [0.3, 300]，|ξ| ≤ 2h；报告相对最小值）")
for name, f in [("费米子 Fock", cs.lnZ_fermion), ("L(1/2,0)", cs.lnZ_ising0), ("Heisenberg", cs.lnZ_heis), ("E8 格", cs.lnZ_E8), ("月光模", ex.lnZ_monster)]:
    worst = np.inf
    for _ in range(2000):
        h = math.exp(rng.uniform(math.log(0.3), math.log(300))); xi = rng.uniform(0, 2 * h)
        s0 = cs.entropy(f, h); sp = cs.entropy(f, 2 * h + xi); sm = cs.entropy(f, 2 * h - xi) if 2 * h - xi > 1e-9 else 0.0
        worst = min(worst, (sp * sp + sm * sm - 4 * s0 * s0) / (4 * s0 * s0))
    print(f"    {name}: {worst:+.5f}")
ent = lambda y: 0.0 if y <= 0 else (math.log(2) if y >= 0.5 else -y * math.log(y) - (1 - y) * math.log(1 - y))
worst = min((ent(2 * h + xi) ** 2 + ent(2 * h - xi) ** 2 - 4 * ent(h) ** 2) / (4 * ent(h) ** 2) for h in np.linspace(0.02, 0.6, 59) for xi in np.linspace(0, 1, 41) if xi <= 2 * h)
print(f"    两能级玩具（精确熵）: {worst:+.5f}")

# ------------------------------------------------------------ R
print("\nR. 第三节的两步")
ok = True; worst = 0.0
for _ in range(2000):
    a, b = np.exp(rng.uniform(-2, 3, size=2)); h0 = math.exp(rng.uniform(-2, 4)); fa, fb = np.exp(rng.uniform(-3, 5, size=2))
    c = (4 * h0 + fa + fb) / (a * a + b * b)
    delta = c * a * a - 2 * h0 - fa
    rp = (2 * h0 + delta + fa) / a; rm = (2 * h0 - delta + fb) / b
    worst = max(worst, abs(rp - c * a), abs(rm - c * b), abs(math.hypot(rp, rm) - (4 * h0 + fa + fb) / math.hypot(a, b)))
    # δ 的这个取法使 r_+² + r_-² 最小
    for d2 in delta + rng.normal(size=5):
        ok &= ((2 * h0 + d2 + fa) / a) ** 2 + ((2 * h0 - d2 + fb) / b) ** 2 >= rp * rp + rm * rm - 1e-9
print(f"  B 的证明：(r_+, r_-) = c(a, b) 的 δ 存在且使 r_+² + r_-² 最小: {ok}，代数误差 {worst:.1e}")
# Gibbs 变分式
lev = np.arange(0, 41); deg = np.array(cs.cum_counts(range(1, 41), 40)); deg = np.diff(np.concatenate([[0], deg])).astype(float)   # p(n), n ≤ 40
worst = 0.0; viol = 0
for x in (0.3, 1.0, 3.0, 10.0):
    w = deg * np.exp(-lev / x); Zx = w.sum(); pstar = w / Zx                 # 每个能层的总概率；层内均匀
    Hstar = float(-(pstar * (np.log(np.where(pstar > 0, pstar, 1)) - np.log(deg))).sum()); mstar = float((pstar * lev).sum())
    worst = max(worst, abs(x * Hstar - mstar - x * math.log(Zx)))
    for _ in range(300):
        pr = rng.dirichlet(np.ones(len(lev)) * rng.uniform(0.2, 3))
        Hp = float(-(pr * (np.log(np.where(pr > 0, pr, 1)) - np.log(deg))).sum()); mp = float((pr * lev).sum())
        viol += (x * Hp - mp > x * math.log(Zx) + 1e-9)
print(f"  sup_p [x H(p) - m(p)] = x ln Z(1/x)（截到 40 层的 Heisenberg）：Boltzmann 权处取等，误差 {worst:.1e}；随机 p 超过上确界的次数 {viol}")

# ------------------------------------------------------------ S
print("\nS. 第四节")
Lc = 2 ** 0.25
print(f"  常数：L = {Lc:.6f}，1/(1 - 1/L) = {1 / (1 - 1 / Lc):.4f}（札记：< 7），2/(L - 1) = {2 / (Lc - 1):.4f}，L^-1/(1 - L^-1)² = {(1 / Lc) / (1 - 1 / Lc) ** 2:.4f}")
ok3 = ok3b = ok4 = True
for _ in range(200000):
    X = rng.uniform(0, 400); H = int(math.exp(rng.uniform(0, 12))) + 1; d = math.log2(2 * H); w = math.sqrt(X)
    tau = rng.uniform(max(X - d, 0), X) if X > 0 else 0.0
    lhs = math.sqrt(2) * tau - 2 * Lc * math.sqrt(tau)
    rhs = Lc * Lc * X - Lc * Lc * d - 2 * Lc * w
    ok3 &= lhs >= rhs - 1e-9
    X2 = max(rhs, 0.0)                                 # X(2H) ≥ 0 且 ≥ rhs
    ok3b &= math.sqrt(X2) >= Lc * w - 2 - Lc * math.sqrt(d) - 1e-9
for _ in range(20000):
    d = rng.uniform(1, 40); n = int(rng.integers(1, 60))
    s1 = sum(math.sqrt(d + j) / Lc ** j for j in range(n)); s2 = sum(2 / Lc ** (j + 1) for j in range(n))
    ok4 &= s1 <= math.sqrt(d) / (1 - 1 / Lc) + (1 / Lc) / (1 - 1 / Lc) ** 2 + 1e-9 and s2 <= 2 / (Lc - 1) + 1e-9
print(f"  (3) 的第二个不等号（τ ∈ [X - d, X]）: {ok3}；由 (3) 到 w(2H) ≥ L w(H) - 2 - L√d: {ok3b}；(4) 里两个级数的上界: {ok4}")
# 真实数据：Heisenberg、Virasoro
Hmax = 8192
for name, gens in [("Heisenberg", lambda N: range(1, N + 1)), ("Virasoro c≥1", lambda N: range(2, N + 1))]:
    b = [0] * (Hmax + 1); b[0] = 1
    for q in gens(Hmax):
        for j in range(q, Hmax + 1):
            b[j] += b[j - q]
    D = list(itertools.accumulate(b))
    okd = True; start = None
    for H in range(1, Hmax // 2 + 1):
        Xh = math.log2(D[H]); d = math.log2(2 * H); w = math.sqrt(Xh)
        mx = max(b[1:H + 1]); tau = math.log2(mx) if mx > 0 else 0.0
        if mx >= 2:
            okd &= tau >= Xh - d - 1e-12 and math.log2(D[2 * H]) >= math.sqrt(2) * tau - 2 * Lc * math.sqrt(tau) - 1e-9
        okd &= math.sqrt(math.log2(D[2 * H])) >= Lc * w - 2 - Lc * math.sqrt(d) - 1e-9
        rhs4 = w - 2 / (Lc - 1) - math.sqrt(d) / (1 - 1 / Lc) - (1 / Lc) / (1 - 1 / Lc) ** 2
        if start is None and rhs4 > 0:
            start = (H, rhs4)
    print(f"  {name}: τ ≥ X - d、(3) 第一个不等号、w(2H) ≥ L w(H) - 2 - L√d 对 H ≤ {Hmax // 2} 全部成立: {okd}；(4) 右端第一次为正的 H: {start}")
# 张量幂夹逼 D_V(floor(H/k))^k ≤ D_W(H) ≤ D_V(H)^k，V 取"每个正整数层恰一个态"的最小情形
for k in (3, 4):
    N = 600
    base = [1] * (N + 1)                               # 真空 + 每层一个态
    cur = [1] + [0] * N
    for _ in range(k):
        new = [0] * (N + 1)
        for i, x in enumerate(cur):
            if x:
                for j in range(N + 1 - i):
                    new[i + j] += x * base[j]
        cur = new
    DW = list(itertools.accumulate(cur)); DV = list(itertools.accumulate(base))
    okk = all(DV[H // k] ** k <= DW[H] <= DV[H] ** k for H in range(1, N + 1))
    print(f"  k = {k}：D_V(⌊H/k⌋)^k ≤ D_W(H) ≤ D_V(H)^k 对 H ≤ {N} 成立: {okk}；D_W(600) = {DW[600]}，与 C(600+k, k) = {math.comb(600 + k, k)} 相等: {DW[600] == math.comb(600 + k, k)}")
# 64 份时 (4) 何时启动（用 D_W(H) ≥ D_V(⌊H/64⌋)^64 ≥ (⌊H/64⌋ + 1)^64 的下界）
for e in (64, 200, 400, 656, 700, 1000):
    lgH = e                                          # H = 2^e
    Xlow = 64 * (lgH - 6)                            # log2 ((H/64)^64)
    rhs4 = math.sqrt(Xlow) - 2 / (Lc - 1) - math.sqrt(lgH + 1) / (1 - 1 / Lc) - (1 / Lc) / (1 - 1 / Lc) ** 2
    print(f"    V^⊗64，H = 2^{e}：w(H) ≥ {math.sqrt(Xlow):.2f}，(4) 右端 ≥ {rhs4:+.2f}")

# ------------------------------------------------------------ T
print("\nT. 截断有限层的误报（Heisenberg 只留 N 层）：A（x = y）与 B（a = 2b）开始失败的温度")
pn = cs.cum_counts(range(1, 201), 200); pn = np.diff(np.concatenate([[0], pn])).astype(float)
def lnZ_trunc(N):
    lv = np.arange(0, N + 1)
    return lambda b: float(np.log(np.sum(pn[:N + 1] * np.exp(-b * lv))))
for N in (1, 2, 5, 10, 20, 50, 100, 200):
    f = lnZ_trunc(N)
    gA = lambda T: fT(f, T) - 2 * fT(f, T / math.sqrt(2))
    gB = lambda T: fT(f, T) + fT(f, T / 2) - 4 * fT(f, T * math.sqrt(5) / 4)
    res = []
    for g in (gA, gB):
        grid = np.exp(np.linspace(math.log(0.05), math.log(200), 4000))
        vals = np.array([g(T) for T in grid])
        badT = grid[vals < -1e-12]
        res.append(badT.min() if len(badT) else None)
    print(f"  N = {N}: A 自 T ≈ {res[0]:.3f} 起失败，B 自 T ≈ {res[1]:.3f} 起失败" if res[0] and res[1] else f"  N = {N}: {res}")

# ------------------------------------------------------------ U
print("\nU. 函数层面 A 与 B 互不蕴含（F(v) = f(√v)）")
F1 = lambda v: math.floor(v)
okA = all(F1(v + w) >= F1(v) + F1(w) for v in np.linspace(0, 9, 91) for w in np.linspace(0, 9, 91))
print(f"  F = ⌊v⌋：超可加（A）{okA}；B 在 v = 2.5, w = 1.5 处：F(v) + F(w) = {F1(2.5) + F1(1.5)} < 4F((v+w)/4) = {4 * F1(1.0)}")
print("  （B 是否反过来蕴含 A，没有判定；a = b 时两式是同一条。）")

# ------------------------------------------------------------ V
print("\nV. 不用几何：(D_W(H) - 1) D_W(H) ≤ 2H² D_W(4H) 加张量幂的起步")
for k in (3, 4, 8):
    # 最小情形 D_V(H) = H + 1 的 k 份：D_W(H) = C(H + k, k)
    seed = next(H for H in range(1, 10 ** 7) if math.comb(H + k, k) > 64 * H * H)
    kap = (math.log2(math.comb(seed + k, k)) - 2 * math.log2(seed) - 6)
    print(f"  k = {k}：最小情形下 D_W(H) = C(H+k, k) > 64H² 的第一个 H = {seed}；于是 log2 D_W(4^j·{seed}) ≥ 2^j × {kap:.4f}")

# 最小情形：真空 + 权 2, 3, 4, ... 各一个态（酉且非平凡时 ω ≠ 0，L_-1 的塔给出其后每层至少一个态）
N = 4 * 4096
base = [1, 0] + [1] * (N - 1)
for k in (8,):
    cur = [1] + [0] * N
    for _ in range(k):
        new = [0] * (N + 1)
        acc = list(itertools.accumulate(cur))                       # 与 base 卷积：new[n] = cur[n] + sum_{j≥2} cur[n-j]
        for n in range(N + 1):
            new[n] = cur[n] + (acc[n - 2] if n >= 2 else 0)
        cur = new
    DW = list(itertools.accumulate(cur))
    seed = next(H for H in range(2, N // 4) if DW[H] > 64 * H * H)
    kap = math.log2(DW[seed]) - 2 * math.log2(seed) - 6
    fail = next((H for H in range(1, N // 4) if (DW[H] - 1) * DW[H] > 2 * H * H * DW[4 * H]), None)
    best = max(((math.log2(DW[H]) - 2 * math.log2(H) - 6) / (2 * k * math.sqrt(H)), H) for H in range(seed, N // 4))
    print(f"  最小情形（真空加权 2,3,... 各一态）的 {k} 份：最早的起点 H0 = {seed}；常数 (log2 D_W(H0) - 2 log2 H0 - 6)/(2k√H0) 在 H0 = {best[1]} 处最大，为 {best[0]:.4f}。"
          f"于是任何非平凡的酉 CFT 型 V 满足 log2 D_V(H) ≥ {best[0]:.4f}·√H（H ≥ {best[1]}）")
    print(f"  这组假想的数本身从 H = {fail} 起不满足粗界：每层只有一个态的谱不可能来自顶点算子代数，真实的 D_W 只会更大")

# ------------------------------------------------------------ W
print("\nW. B 推广到模：f_M(a) + f_M(b) ≥ 2 f_V(m) + 2 f_M(m)，m = sqrt(a²+b²)/2")
def scanBmod(lnZV, lnZM):
    best = (np.inf, None, None); rel = np.inf
    fM = {T: fT(lnZM, T) for T in Ts}
    for a in Ts:
        for b in Ts:
            m = math.sqrt(a * a + b * b) / 2
            val = fM[a] + fM[b] - 2 * fT(lnZV, m) - 2 * fT(lnZM, m)
            if val < best[0]:
                best = (val, a, b)
            if fM[a] + fM[b] > 1e-9:
                rel = min(rel, val / (fM[a] + fM[b]))
    return best, rel
modcases = [("V=L(1/2,0), M=L(1/2,1/2)", cs.lnZ_ising0, cs.lnZ_ising12, 0.5, 0.5, 1.0), ("V=L(1/2,0), M=L(1/2,1/16)", cs.lnZ_ising0, cs.lnZ_ising116, 0.5, 0.5, math.sqrt(2)),
            ("V=L(1/2,0), M=Fock", cs.lnZ_ising0, cs.lnZ_fermion, None, None, None), ("V=Vir(c=1), M=Heisenberg", cs.lnZ_vir, cs.lnZ_heis, None, None, None),
            ("V=A1, M=另一陪集", cs.lnZ_A1, ex.lnZ_A1_half, 1.0, 1 / math.sqrt(2), 1.0)]
for name, fV, fM, c, S00, dM in modcases:
    (v, a, b), rel = scanBmod(fV, fM)
    line = f"  {name}: min = {v:+.2e}（a = {a:.3f}, b = {b:.3f}），最小相对余量 {rel:+.2e}"
    if c is not None:
        a, b = 20.0, 10.0; m = math.sqrt(a * a + b * b) / 2
        val = fT(fM, a) + fT(fM, b) - 2 * fT(fV, m) - 2 * fT(fM, m)
        pred = (a + b - 2 * m) * math.log(dM) + (4 * m - a - b) * abs(math.log(S00)) + c / 12
        line += f"；a = 20, b = 10 处 {val:.6f}，预期 (a+b-2m) ln d_M + (4m-a-b)|ln S00| + c/12 = {pred:.6f}"
    print(line)
worstm = np.inf
for (p_, pp) in [(3, 4), (4, 5), (5, 6), (2, 5), (3, 5), (2, 7)]:
    fV = mm.lnZ_minimal(p_, pp, 1, 1)
    mods = sorted({(r, s_) if (r, s_) <= (p_ - r, pp - s_) else (p_ - r, pp - s_) for r in range(1, p_) for s_ in range(1, pp)})
    for (r, s_) in mods:
        (v, a, b), rel = scanBmod(fV, mm.lnZ_minimal(p_, pp, r, s_))
        worstm = min(worstm, rel)
print(f"  六个极小模型的全部模：最小相对余量 {worstm:+.2e}")
