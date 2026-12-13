# -*- coding: utf-8 -*-
"""手征能层：第一阶段补充例子。
J. 不等式 (T) 在网格上的最小余量（科学记数法），以及固定 θ = π/4 时余量随温度的变化（费米子）。
K. 月光模 V♮（c = 24，Z = q J(q)）。
L. 推论 Z_M(β) ≥ Z_V(β)。
M. 熵形式的饱和：S(2x)² / (2 S(x)²)。
N. 只用一种次序的粗界 (D_V(H) - 1) D_M(E) ≤ 2 H² D_M(2E + 2H)，及其递推的起点。
"""
import math
import numpy as np
from scipy.optimize import minimize_scalar
import importlib.util, io, contextlib, os
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("cs", os.path.join(here, "chiral_shell_checks.py"))
cs = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(cs)

# ------------------------------------------------------------ 月光模
def j_coeffs(N):
    sig3 = [0] * (N + 2)
    for d in range(1, N + 2):
        for m in range(d, N + 2, d):
            sig3[m] += d ** 3
    E4 = [1] + [240 * sig3[n] for n in range(1, N + 2)]
    def mul(a, b):
        out = [0] * (N + 2)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b[:N + 2 - i]):
                    out[i + j] += x * y
        return out
    E43 = mul(mul(E4, E4), E4)
    P = [1] + [0] * (N + 1)                  # prod (1 - q^n)^24
    for n in range(1, N + 2):
        for _ in range(24):
            for k in range(N + 1, n - 1, -1):
                P[k] -= P[k - n]
    # j = E4³ / (q P)：j q = E4³ / P
    inv = [0] * (N + 2); inv[0] = 1
    for k in range(1, N + 2):
        inv[k] = -sum(P[i] * inv[k - i] for i in range(1, k + 1))
    jq = mul(E43, inv)                       # jq[k] 是 j 中 q^{k-1} 的系数
    return jq
JQ = j_coeffs(40)
assert JQ[0] == 1 and JQ[1] == 744 and JQ[2] == 196884 and JQ[3] == 21493760
def lnZ_monster(b):
    bs = max(b, 4 * math.pi ** 2 / b)        # J(q) = J(q~)
    x = math.exp(-bs)
    tail = sum(JQ[k] * x ** k for k in range(2, 41))     # J q = 1 + 196884 q² + ...
    return -b + bs + math.log1p(tail)

print("J. (T) 的最小余量（绝对值；网格 70 × 61）")
betas = np.exp(np.linspace(math.log(0.03), math.log(40), 70))
thetas = np.linspace(0.02, math.pi / 2 - 0.02, 61)
def scan(fV, fM):
    best = (np.inf, None, None)
    for b in betas:
        fm = fM(b) / b
        for th in thetas:
            c, s = math.cos(th), math.sin(th)
            val = fm - fV(b / c) * c / b - fM(b / s) * s / b
            if val < best[0]:
                best = (val, b, th)
    return best
cases = [("费米子 Fock（超代数）", cs.lnZ_fermion, cs.lnZ_fermion), ("L(1/2,0)", cs.lnZ_ising0, cs.lnZ_ising0), ("V=L(1/2,0), M=L(1/2,1/2)", cs.lnZ_ising0, cs.lnZ_ising12),
         ("V=L(1/2,0), M=L(1/2,1/16)", cs.lnZ_ising0, cs.lnZ_ising116), ("V=L(1/2,0), M=Fock", cs.lnZ_ising0, cs.lnZ_fermion), ("Heisenberg", cs.lnZ_heis, cs.lnZ_heis),
         ("Virasoro c≥1", cs.lnZ_vir, cs.lnZ_vir), ("V=Vir(c=1), M=Heisenberg", cs.lnZ_vir, cs.lnZ_heis), ("A1 格", cs.lnZ_A1, cs.lnZ_A1), ("E8 格", cs.lnZ_E8, cs.lnZ_E8),
         ("月光模", lnZ_monster, lnZ_monster), ("两能级玩具", cs.lnZ_toy, cs.lnZ_toy)]
for name, fV, fM in cases:
    v, b, th = scan(fV, fM)
    print(f"  {name}: min = {v:+.3e}（β = {b:.3f}, θ = {th:.3f}）")
print("  θ = π/4 时的余量 Ψ(T) - 2Ψ(T/√2)：")
for name, f, c in [("费米子 Fock", cs.lnZ_fermion, 0.5), ("Heisenberg", cs.lnZ_heis, 1.0), ("月光模", lnZ_monster, 24.0)]:
    row = []
    for b in (8.0, 4.0, 2.0, 1.0, 0.5, 0.2, 0.1, 0.05):
        psi = f(b) / b; gap = psi - 2 * f(b * math.sqrt(2)) / (b * math.sqrt(2))
        row.append(f"β={b:g}: Ψ={psi:.4g}, 余量={gap:.4g}")
    print(f"    {name}（c/24 = {c / 24:.5f}）: " + "； ".join(row))

print("\nL. 推论 Z_M(β) ≥ Z_V(β)：min_β [ln Z_M - ln Z_V]，β ∈ [0.03, 40]")
def lnZ_A1_half(b):                           # A1 格的非平凡陪集，Δ = 1/4：sum_n q^{n² + n}
    n = np.arange(-int(math.sqrt(60 / b)) - 4, int(math.sqrt(60 / b)) + 4)
    return cs.lnZ_heis(b) + math.log(float(np.sum(np.exp(-b * (n * n + n)))))
bb = np.exp(np.linspace(math.log(0.03), math.log(40), 400))
for name, fV, fM in [("L(1/2,1/2) 对 L(1/2,0)", cs.lnZ_ising0, cs.lnZ_ising12), ("L(1/2,1/16) 对 L(1/2,0)", cs.lnZ_ising0, cs.lnZ_ising116),
                     ("Fock 对 L(1/2,0)", cs.lnZ_ising0, cs.lnZ_fermion), ("A1 的另一个陪集 对 A1", cs.lnZ_A1, lnZ_A1_half), ("Heisenberg 对 Virasoro(c=1)", cs.lnZ_vir, cs.lnZ_heis)]:
    d = np.array([fM(b) - fV(b) for b in bb])
    print(f"  {name}: min = {d.min():+.3e}（β = {bb[d.argmin()]:.3f}），β = 0.03 处 {d[0]:.4f}")

print("\nM. 熵形式的饱和：S(2x)² / (2 S(x)²)，S(x) = inf_β [βx + ln Z(β)]")
for name, f in [("费米子 Fock", cs.lnZ_fermion), ("L(1/2,0)", cs.lnZ_ising0), ("Heisenberg", cs.lnZ_heis), ("E8 格", cs.lnZ_E8), ("月光模", lnZ_monster), ("两能级玩具", cs.lnZ_toy)]:
    row = []
    for x in (0.25, 1, 4, 16, 64, 256, 1024):
        if name == "两能级玩具":             # 精确式：x < 1/2 时为二元熵，其后恒为 ln 2（下确界在 β → 0 处取到，数值搜索会偏大）
            ent = lambda y: math.log(2) if y >= 0.5 else -y * math.log(y) - (1 - y) * math.log(1 - y)
            s1 = ent(x); s2 = ent(2 * x)
        else:
            s1 = cs.entropy(f, x); s2 = cs.entropy(f, 2 * x)
        row.append(f"x={x:g}: {s2 * s2 / (2 * s1 * s1):.4f}")
    print(f"  {name}: " + "； ".join(row))

print("\nN. 只用一种次序的粗界 (D(H) - 1) D(E) ≤ 2H² D(2E + 2H)")
Hmax = 1200
Dh = cs.cum_counts(range(1, 4 * Hmax + 1), 4 * Hmax)
Dv = cs.cum_counts(range(2, 4 * Hmax + 1), 4 * Hmax)
for name, D in [("Heisenberg", Dh), ("Virasoro c≥1", Dv)]:
    ok = all((D[H] - 1) * D[E] <= 2 * H * H * D[2 * E + 2 * H] for H in range(1, 200, 7) for E in range(0, 200, 11))
    seed = next(H for H in range(1, Hmax) if D[H] > 64 * H * H)
    ratios = [f"H={H}: {math.log2(D[4 * H]) / math.log2(D[H]):.3f}" for H in (16, 64, 256, 1024)]
    kappa = (math.log2(D[seed]) - 2 * math.log2(seed) - 6) / (2 * math.sqrt(seed))
    print(f"  {name}: 网格上成立 {ok}；第一个满足 D(H) > 64H² 的 H = {seed}（由它得到的常数 {kappa:.4f}，而 log2 D(H)/√H 在 H = 4096 处为 {math.log2(D[4096]) / 64:.3f}）；log2D(4H)/log2D(H)： " + "； ".join(ratios))
