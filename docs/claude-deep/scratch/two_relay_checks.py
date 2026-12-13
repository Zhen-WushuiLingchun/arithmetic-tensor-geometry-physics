# -*- coding: utf-8 -*-
"""双中继命题的几何部分核查（不涉及张量本身，只核对价格上界里的初等几何）。

记号：X± 放在 ±e，Y± 放在 ±f，|e|=|f|=1，<e,f>=c。
      phi_+(p) = t|e-p| + u|f-p| + rho|p|   （中继 + 的两个中心放在 ±p）
      phi_-(q) = t|e-q| + u|f+q| + rho|q|   （中继 - 的两个中心放在 ±q）
      一条路径的价格上界是 2n*phi，目标价格是 2n(t+u)。

(1) 区域：存在 c∈(-1,1) 使 k_+>rho_+ 且 k_->rho_-  <=>  max(rho)<t+u 且 rho_+^2+rho_-^2<2(t^2+u^2)。
(2) min_p phi_+(p) < t+u  <=>  k_+ > rho_+；二次界 t+u-(k-rho)^2/(2(t+u))；内点情形的闭式。
(3) 对称情形 t=u=1, c=0 的精确指数 c(rho)，以及 n=64, rho=1 的数值。
(4) 指数对 c 的优化（示例）。
(5) d 维时 I = (I - SWAP) + SWAP 的两个割秩。
"""
import math
import random
import numpy as np
from scipy.optimize import minimize

random.seed(20261214)
np.random.seed(20261214)

def k_pm(t, u, c):
    return math.sqrt(t * t + u * u + 2 * t * u * c), math.sqrt(t * t + u * u - 2 * t * u * c)

# ---------------------------------------------------------------- (1)
print("(1) 区域等价")
bad = 0; inside = 0
N = 200000
for _ in range(N):
    t, u = random.uniform(0.05, 3), random.uniform(0.05, 3)
    rp, rm = random.uniform(0, 1.3 * (t + u)), random.uniform(0, 1.3 * (t + u))
    S = t * t + u * u
    cond = max(rp, rm) < t + u and rp * rp + rm * rm < 2 * S
    lo = max(-1.0, (rp * rp - S) / (2 * t * u)); hi = min(1.0, (S - rm * rm) / (2 * t * u))
    exists = lo < hi
    if exists:
        c = (lo + hi) / 2
        kp, km = k_pm(t, u, c)
        assert kp > rp and km > rm, (t, u, rp, rm, c)
    bad += (cond != exists); inside += cond
print(f"  随机 {N} 组参数：两种判据不一致 {bad} 次；落在强逆区内 {inside} 次")
# 中点 c=(rho_+^2-rho_-^2)/(4tu) 不一定在 (-1,1) 内的例子
t, u, rp, rm = 1.0, 3.0, 3.9, 0.1
print(f"  例：t={t}, u={u}, rho_+={rp}, rho_-={rm}：(rho_+^2-rho_-^2)/(4tu) = {(rp*rp-rm*rm)/(4*t*u):.4f} > 1，"
      f"但可选区间是 ({max(-1,(rp*rp-t*t-u*u)/(2*t*u)):.4f}, {min(1,(t*t+u*u-rm*rm)/(2*t*u)):.4f})")

# ---------------------------------------------------------------- (2)
print("\n(2) 单条路径的几何上界")
def phi_min(t, u, c, rho, sign=+1):
    e = np.array([1.0, 0.0]); f = np.array([c, math.sqrt(1 - c * c)]) * sign
    fun = lambda p: t * np.linalg.norm(e - p) + u * np.linalg.norm(f - p) + rho * np.linalg.norm(p)
    best = t + u
    for start in ([0.0, 0.0], 0.3 * (t * e + u * f) / (np.linalg.norm(t * e + u * f) + 1e-12), 0.5 * e, 0.5 * f, e, f):
        r = minimize(fun, np.array(start, float), method="Nelder-Mead",
                     options={"xatol": 1e-11, "fatol": 1e-13, "maxiter": 20000})
        best = min(best, r.fun)
    return best

viol_iff = viol_quad = 0; checked_closed = 0; maxdev = 0.0; trials = 3000
for _ in range(trials):
    t, u = random.uniform(0.2, 2), random.uniform(0.2, 2)
    c = random.uniform(-0.95, 0.95)
    rho = random.uniform(0, 1.2 * (t + u))
    k = k_pm(t, u, c)[0]
    m = phi_min(t, u, c, rho)
    saving = t + u - m
    if (saving > 1e-7) != (k > rho + 1e-9) and abs(k - rho) > 1e-4:
        viol_iff += 1
    if k > rho:
        quad = (k - rho) ** 2 / (2 * (t + u))
        if saving < quad - 1e-7:
            viol_quad += 1
        # 内点情形的闭式：三个权 (t,u,rho) 满足三角不等式，且最优点不在端点
        if abs(t - u) < rho:
            psi = math.acos((rho * rho - t * t - u * u) / (2 * t * u)); theta = math.acos(c)
            closed = math.sqrt(t * t + u * u + 2 * t * u * math.cos(psi - theta))
            e = np.array([1.0, 0.0]); f = np.array([c, math.sqrt(1 - c * c)])
            at_e = u * np.linalg.norm(f - e) + rho; at_f = t * np.linalg.norm(e - f) + rho
            if m < min(at_e, at_f) - 1e-6:       # 最优点确实不在端点
                checked_closed += 1; maxdev = max(maxdev, abs(closed - m))
print(f"  {trials} 组随机参数：'有节省 <=> k>rho' 不符 {viol_iff} 次；二次界被违反 {viol_quad} 次")
print(f"  内点情形 {checked_closed} 组：闭式 sqrt(t^2+u^2+2tu cos(psi-theta)) 与数值最小值的最大偏差 {maxdev:.2e}")

# ---------------------------------------------------------------- (3)
print("\n(3) 对称情形 t=u=1, c=0")
for rho in (0.0, 0.5, 1.0, 1.3, 1.4):
    m = phi_min(1, 1, 0, rho)
    exact = (rho + math.sqrt(4 - rho * rho)) / math.sqrt(2)
    cexp = (2 * math.sqrt(2) - rho - math.sqrt(4 - rho * rho)) / 2
    quad = (math.sqrt(2) - rho) ** 2 / (2 * math.sqrt(2) * 2)
    print(f"  rho={rho:.1f}: min phi 数值 {m:.8f}，闭式 {exact:.8f}；精确指数 c(rho)={cexp:.5f}，二次界给出的指数 {quad:.5f}")
c1 = (2 * math.sqrt(2) - 1 - math.sqrt(3)) / 2
print(f"  n=64, rho=1: 2^(1-64 c(1)) = {2 ** (1 - 64 * c1):.4f}  (c(1) = {c1:.5f})")
ns = next(n for n in range(1, 10000) if 2 ** (1 - n * c1) < 1)
print(f"  界开始小于 1 的最小 n: {ns}；小于 1/4 的最小 n: {next(n for n in range(1, 10000) if 2 ** (1 - n * c1) < 0.25)}")

# ---------------------------------------------------------------- (4)
print("\n(4) 指数对夹角的优化（示例）")
def exponent(t, u, c, rp, rm):
    gap = 2 * (t + u) - 2 * max(phi_min(t, u, c, rp, +1), phi_min(t, u, -c, rm, +1))   # f -> -f 等价于 c -> -c
    width = math.sqrt(2 + 2 * c) + math.sqrt(2 - 2 * c)
    return gap / width
for (t, u, rp, rm) in [(1, 1, 1, 1), (1, 1, 1.6, 0.6), (1, 2, 2.2, 1.5), (1, 3, 3.9, 0.1)]:
    S = t * t + u * u
    lo = max(-1.0, (rp * rp - S) / (2 * t * u)); hi = min(1.0, (S - rm * rm) / (2 * t * u))
    grid = np.linspace(lo, hi, 203)[1:-1]
    vals = [exponent(t, u, c, rp, rm) for c in grid]
    j = int(np.argmax(vals))
    print(f"  t={t}, u={u}, rho=({rp},{rm}): 可选 c∈({lo:.3f},{hi:.3f})，最优 c≈{grid[j]:.3f}，指数 E≈{vals[j]:.5f}"
          f"（F ≤ 2^(1-nE)）")

# ---------------------------------------------------------------- (5)
print("\n(5) I = (I - SWAP) + SWAP 的割秩")
for d in (2, 3, 4, 5):
    D = d * d
    I = np.eye(D)
    SW = np.zeros((D, D))
    for i in range(d):
        for j in range(d):
            SW[i * d + j, j * d + i] = 1
    A = I - SW                      # 割 1（X+Y+ | X-Y-）上的矩阵
    # 割 2（X+Y- | X-Y+）：对 Y 因子作部分转置
    pt = lambda M: M.reshape(d, d, d, d).transpose(0, 3, 2, 1).reshape(D, D)
    print(f"  d={d}: rank_1(I-SWAP) = {np.linalg.matrix_rank(A)} (= d(d-1)/2 = {d*(d-1)//2});  "
          f"rank_2(SWAP) = {np.linalg.matrix_rank(pt(SW))};  rank_2(I) = {np.linalg.matrix_rank(pt(I))}")
