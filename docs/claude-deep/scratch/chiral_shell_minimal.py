# -*- coding: utf-8 -*-
"""手征能层：极小模型上的检验（第一阶段）。
O. Virasoro 极小模型 (p, p')，V = L(c,0)，M 跑遍全部不可约模。Rocha-Caridi 特征标。
   检查 (T) 与推论 Z_M ≥ Z_V。酉的：(3,4)、(4,5)、(5,6)。
   非酉但单且自对偶的：(2,5)（Lee-Yang）、(3,5)、(2,7)。引理 1、命题 3(i)、命题 4 只用到不变型非退化，
   所以这些例子也应满足 (T)；它们是对推导的压力测试（c < 0，c/24 项变号）。
"""
import math
import numpy as np

def lnZ_minimal(p, pp, r, s):
    def f(b):
        q = math.exp(-b)
        N = int(60 / b) + 5
        n = np.arange(1, N + 1)
        lneta = -float(np.sum(np.log1p(-np.exp(-b * n))))
        tot = 0.0
        K = int(math.sqrt(60 / (b * p * pp))) + 3
        for k in range(-K, K + 1):
            e1 = k * (k * p * pp + r * pp - s * p)
            e2 = (k * p + r) * (k * pp + s)
            tot += math.exp(-b * e1) - math.exp(-b * e2)
        return lneta + math.log(tot)
    return f

betas = np.exp(np.linspace(math.log(0.05), math.log(30), 60))
thetas = np.linspace(0.03, math.pi / 2 - 0.03, 41)
def scan(fV, fM):
    best = (np.inf, None, None); rel = np.inf
    for b in betas:
        fm = fM(b) / b
        for th in thetas:
            c, s = math.cos(th), math.sin(th)
            val = fm - fV(b / c) * c / b - fM(b / s) * s / b
            if val < best[0]:
                best = (val, b, th)
            if fm > 1e-9:
                rel = min(rel, val / fm)
    return best, rel

print("O. 极小模型")
for (p, pp) in [(3, 4), (4, 5), (5, 6), (2, 5), (3, 5), (2, 7)]:
    c = 1 - 6 * (p - pp) ** 2 / (p * pp)
    fV = lnZ_minimal(p, pp, 1, 1)
    mods = sorted({(r, s) if (r, s) <= (p - r, pp - s) else (p - r, pp - s) for r in range(1, p) for s in range(1, pp)})
    hmin = min(((r * pp - s * p) ** 2 - (p - pp) ** 2) / (4 * p * pp) for r, s in mods)
    ceff = c - 24 * hmin
    line = []
    worst_T = np.inf; worst_Z = np.inf; worst_rel = np.inf
    for (r, s) in mods:
        fM = lnZ_minimal(p, pp, r, s)
        (v, b, th), rel = scan(fV, fM)
        worst_T = min(worst_T, v); worst_rel = min(worst_rel, rel)
        if (r, s) != (1, 1):
            worst_Z = min(worst_Z, min(fM(b) - fV(b) for b in betas))
    # 高温端 V = M 的余量
    b = 0.05; th = math.pi / 4
    gap = fV(b) / b - 2 * fV(b * math.sqrt(2)) / (b * math.sqrt(2))
    print(f"  ({p},{pp})：c = {c:.4f}，c_eff = {ceff:.4f}，{len(mods)} 个模；(T) 的最小余量 {worst_T:+.2e}，最小相对余量 {worst_rel:+.2e}；M ≠ V 时 min(ln Z_M - ln Z_V) = {worst_Z:+.2e}；"
          f"β ln Z_V 在 β = 0.05 处 {b * fV(b):.4f}（π² c_eff/6 = {math.pi ** 2 * ceff / 6:.4f}）；V = M、θ = π/4、β = 0.05 的余量 {gap:.4f}")
