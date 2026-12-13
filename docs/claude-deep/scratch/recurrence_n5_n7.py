# -*- coding: utf-8 -*-
"""N=5、7 环上 Hadamard 行走的回归指数：补充数值。

约定：U = S (1 ⊗ H)，位置 ⊗ 硬币；硬币态 0 向右移一格，硬币态 1 向左移一格。
      eps(q) = || U^q - I ||_op（谱范数），T(eps) = min{ q >= 1 : eps(q) <= eps }。

(1) 直接用矩阵幂算 eps(q)（q <= 4000），与本征相位公式对照，并暴力求 T(eps)。
(2) N=7：eps(14 m) = 2 |sin(pi m beta)|，beta = 7 arccos(-3/4) / (2 pi)。用连分数把 m 推到 10^60。
(3) N=5：eps(2 m) = 2 max_k |sin(pi m gamma_k)|，gamma_k = theta_k / pi。
    用三维格的 LLL 约化加小系数枚举找同时逼近，把 m 推到 10^40。
"""
import itertools
import math
import numpy as np
import mpmath as mp
from sympy import ZZ, QQ
from sympy.polys.matrices import DomainMatrix

# ---------------------------------------------------------------- (1)
def walk_unitary(N):
    H = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
    U = np.zeros((2 * N, 2 * N))
    for j in range(N):
        for c_in in range(2):
            for c_out in range(2):
                j_out = (j + 1) % N if c_out == 0 else (j - 1) % N
                U[2 * j_out + c_out, 2 * j + c_in] += H[c_out, c_in]
    return U

def eps_formula(N, q):
    """由本征值 ±1, ±e^{±i theta_k} 算 eps(q)。"""
    if q % 2:
        return 2.0
    ks = range(1, (N - 1) // 2 + 1)
    return max(2 * abs(math.sin(q * math.asin(math.sin(2 * math.pi * k / N) / math.sqrt(2)) / 2)) for k in ks)

print("(1) 矩阵幂直接核对")
for N in (5, 7):
    U = walk_unitary(N)
    assert np.allclose(U @ U.T, np.eye(2 * N))
    ev = np.linalg.eigvals(U)
    pred = [1, -1]
    for k in range(1, (N - 1) // 2 + 1):
        th = math.asin(math.sin(2 * math.pi * k / N) / math.sqrt(2))
        for s1 in (1, -1):
            for s2 in (1, -1):
                pred += [s1 * complex(math.cos(th), s2 * math.sin(th))]
    unmatched = [z for z in ev if min(abs(z - w) for w in pred) > 1e-9]
    missing = [w for w in pred if min(abs(z - w) for z in ev) > 1e-9]
    print(f"  N={N}: 本征值 {len(ev)} 个，与预言集合 {{±1, ±e^(±iθ_k)}} 的不匹配数: {len(unmatched)}, 缺失数: {len(missing)}")
    P = np.eye(2 * N)
    worst = 0.0
    eps_list = [None]
    for q in range(1, 4001):
        P = P @ U
        e = np.linalg.norm(P - np.eye(2 * N), 2)
        eps_list.append(e)
        worst = max(worst, abs(e - eps_formula(N, q)))
    print(f"        q<=4000 时矩阵范数与相位公式的最大偏差: {worst:.2e}")
    for target in (0.5, 0.3, 0.1, 0.05):
        T = next((q for q in range(1, 4001) if eps_list[q] <= target), None)
        print(f"        T({target}) = {T}" + (f"   (eps = {eps_list[T]:.4f})" if T else "   (> 4000)"))
    if N == 7:
        low = min(eps_list[q] for q in range(1, 4001) if q % 14)
        print(f"        q 不是 14 的倍数时 eps(q) 的最小值: {low:.4f}  (下界 sin(pi/7) = {math.sin(math.pi/7):.4f})")

# ---------------------------------------------------------------- (2)
mp.mp.dps = 160
print("\n(2) N=7：beta = 7 arccos(-3/4)/(2 pi) 的连分数")
beta = 7 * mp.acos(mp.mpf(-3) / 4) / (2 * mp.pi)
print("    beta =", mp.nstr(beta, 40))
x = beta
pq = []
h0, h1, k0, k1 = 0, 1, 1, 0
quots = []
for n in range(120):
    a = int(mp.floor(x))
    quots.append(a)
    h0, h1 = h1, a * h1 + h0
    k0, k1 = k1, a * k1 + k0
    pq.append((h1, k1))
    fr = x - a
    if fr < mp.mpf(10) ** (-140):
        break
    x = 1 / fr
    if k1 > 10 ** 62:
        break
print("    前 60 个部分商:", quots[:60])
print("    最大部分商（前 %d 个）: %d" % (len(quots), max(quots[1:])))
print("    收敛分母 m_n、eps(14 m_n) 与指数比：")
print("          m_n (位数)     eps(14 m)      eps*T      log(1/eps)/log T")
shown = 0
ratios = []
for (h, k) in pq[2:]:
    e = 2 * abs(mp.sin(mp.pi * k * beta))
    T = 14 * k
    r = float(mp.log(1 / e) / mp.log(T))
    ratios.append((len(str(k)), r, float(e * T)))
    if shown < 400 and (len(str(k)) in (1, 2, 3, 5, 8, 12, 20, 30, 40, 50, 60)):
        print(f"      {len(str(k)):3d} 位   {mp.nstr(e, 6):>14s}   {float(e*T):8.3f}   {r:.4f}")
        shown += 1
print("    eps*T 在全部收敛分母上的范围: [%.3f, %.3f]" % (min(r[2] for r in ratios), max(r[2] for r in ratios)))
print("    最后 10 个收敛分母的 log(1/eps)/log T:", [round(r[1], 4) for r in ratios[-10:]])

# ---------------------------------------------------------------- (3)
print("\n(3) N=5：(gamma_1, gamma_2) 的同时逼近（LLL + 小系数枚举）")
g = [mp.asin(mp.sin(2 * mp.pi * k / 5) / mp.sqrt(2)) / mp.pi for k in (1, 2)]
print("    gamma_1 =", mp.nstr(g[0], 30), "  gamma_2 =", mp.nstr(g[1], 30))

def err(m):
    return max(abs(m * gi - mp.nint(m * gi)) for gi in g)

found = {}
for a2 in range(4, 81):          # m ~ 10^(a2/2)
    a = a2 / 2
    P = int(1.5 * a) + 25
    K = 10 ** P
    S = max(1, 10 ** int(round(P - 1.5 * a)))
    B = DomainMatrix([[S, int(mp.nint(K * g[0])), int(mp.nint(K * g[1]))],
                      [0, K, 0], [0, 0, K]], (3, 3), ZZ)
    R = B.lll(delta=QQ(3, 4)).to_Matrix().tolist()
    for c in itertools.product(range(-3, 4), repeat=3):
        if c == (0, 0, 0):
            continue
        v0 = sum(ci * int(R[i][0]) for i, ci in enumerate(c))
        m = abs(v0) // S
        if m >= 1 and m not in found:
            found[m] = err(m)

ms = sorted(found)
records, best = [], mp.mpf(10)
for m in ms:
    if found[m] < best:
        best = found[m]
        records.append((m, found[m]))
print(f"    找到的候选 m 共 {len(ms)} 个，其中前缀最小（记录）{len(records)} 个")
print("       m (位数)        max||m gamma||     eps(2m)*sqrt(2m)    log(1/eps)/log T")
vals = []
for m, e in records:
    eps = 2 * mp.sin(mp.pi * e)
    T = 2 * m
    c = float(eps * mp.sqrt(T))
    r = float(mp.log(1 / eps) / mp.log(T)) if T > 4 else float('nan')
    vals.append((len(str(m)), c, r))
for i, (m, e) in enumerate(records):
    if i % max(1, len(records) // 24) == 0 or i == len(records) - 1:
        d, c, r = vals[i]
        print(f"      {d:3d} 位   {mp.nstr(e, 6):>14s}   {c:10.3f}          {r:.4f}")
cs = [v[1] for v in vals if v[0] >= 3]
print("    eps*sqrt(T) 在记录点上的范围（m >= 100）: [%.3f, %.3f]" % (min(cs), max(cs)))
print("    最后 8 个记录点的 log(1/eps)/log T:", [round(v[2], 4) for v in vals[-8:]])
# 与暴力搜索的记录点对照（qwalk5_revival.py 给出的 t = 2m）
brute = [264, 6142, 28086, 68720, 96806, 352996, 774712, 1030902, 3189512, 8184638, 20589690, 28774328, 49364018]
hit = [t for t in brute if t // 2 in found]
print(f"    暴力搜索的 13 个记录步数中，LLL 方法找回 {len(hit)} 个：缺 {[t for t in brute if t not in hit]}")
