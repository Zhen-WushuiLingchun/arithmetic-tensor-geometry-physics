# -*- coding: utf-8 -*-
"""素数格环上的量子行走：第一阶段补充核查。

F. 偶数步的下界 L >= 8S/p² >= 2ε²/p²（S = sum_k sin²(mφ_k)，ε = ‖U^q - I‖）。
G. 理想 (6 + c_j) 两两互素：结式 Res(m_p(t), m_p 的另一共轭) 只含素数 p；
   这里直接核对 gcd(P_p, p) = 1 与 P_p 的素因子处 6 + c_j 的根互不相同。
H. p = 7 的显式平方根：6 + c_1 = (13/g)²。
I. 一般硬币：行列式相同的 2×2 块之和是四元数的倍数（与 v 无关的原因），随机复硬币检验。
"""
import math
import numpy as np
import mpmath as mp

rng = np.random.default_rng(11)

# ------------------------------------------------------------ F
print("F. 偶数步下界")
worst = np.inf; worst2 = np.inf; Tmax = 0.0
for p in (3, 5, 7, 11, 13, 17, 19, 23):
    n = (p - 1) // 2
    for a in list(rng.uniform(0.01, 0.99, 6)) + [0.5, 0.999, 0.001]:
        k = np.arange(1, n + 1); th = 2 * np.pi * k / p
        phi = np.arcsin(np.sqrt(a) * np.sin(th))
        t = np.sqrt((1 - a) / a) * np.tan(phi)
        Tmax = max(Tmax, float(np.sum(t * t)) / n)
        m = np.arange(1, 200001)[:, None]
        psi = 2 * m * phi
        sig = np.sin(psi / 2) ** 2
        S = sig.sum(axis=1)
        v = 2 * (np.sin(psi) * t).sum(axis=1)
        L = (8 * p * S - 16 * S * S - v * v) / p ** 2
        eps2 = 4 * sig.max(axis=1)
        worst = min(worst, float(np.min(L * p ** 2 / (8 * S))))
        worst2 = min(worst2, float(np.min(L * p ** 2 / (2 * eps2))))
print(f"  p ≤ 23，九种 a，m ≤ 2·10^5：min L·p²/(8S) = {worst:.6f}（应 ≥ 1）；min L·p²/(2ε²) = {worst2:.6f}（应 ≥ 1）")
print(f"  sum_k t_k² / n 的最大值 = {Tmax:.6f}（应 < 1）")

# ------------------------------------------------------------ G
print("\nG. (6 + c_j) 两两互素")
def pell(nmax):
    P = [0, 1]
    for _ in range(nmax - 1):
        P.append(2 * P[-1] + P[-2])
    return P
def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]
P = pell(520)
bad = [p for p in primes_upto(500)[1:] if math.gcd(P[p], p) != 1]
print(f"  奇素数 p ≤ 500 中 p | P_p 的: {bad}（P_p ≡ (2/p) mod p，应为空）")
# 判别式：prod_{i<j} (c_i - c_j)² = p^{(p-3)/2}
mp.mp.dps = 60
for p in (5, 7, 11, 13):
    n = (p - 1) // 2
    c = [2 * mp.cos(2 * mp.pi * j / p) for j in range(1, n + 1)]
    disc = mp.fprod((c[i] - c[j]) ** 2 for i in range(n) for j in range(i + 1, n))
    print(f"  p={p}: prod (c_i - c_j)² = {mp.nstr(disc, 15)}，p^((p-3)/2) = {p ** ((p - 3) // 2)}")

# ------------------------------------------------------------ H
print("\nH. p = 7 的显式平方根")
c = 2 * mp.cos(2 * mp.pi / 7)
cs = [2 * mp.cos(2 * mp.pi * j / 7) for j in (1, 2, 3)]
g23 = mp.sqrt((6 + cs[1]) * (6 + cs[2]))
print("  sqrt((6+c_2)(6+c_3)) - (7 + 2c - 3c²) =", mp.nstr(g23 - (7 + 2 * c - 3 * c * c), 5))
r1 = mp.sqrt(6 + cs[0])
print("  sqrt(6+c_1) 与 1, c, c² 的整数关系:", mp.pslq([r1, 1, c, c * c], maxcoeff=1000), "；sqrt(6+c_1)·g_23 =", mp.nstr(r1 * g23, 20))

# ------------------------------------------------------------ I
print("\nI. 任意 2×2 幺正硬币：回归概率与硬币初态无关")
def haar(n):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))
worst = 0.0
for size in (3, 4, 5, 6, 7, 10):
    for _ in range(5):
        C = haar(2)
        U = np.zeros((2 * size, 2 * size), dtype=complex)
        for x in range(size):
            for cin in (0, 1):
                for cout in (0, 1):
                    xn = (x + 1) % size if cout == 0 else (x - 1) % size
                    U[2 * xn + cout, 2 * x + cin] += C[cout, cin]
        Uq = np.eye(2 * size, dtype=complex)
        for q in range(1, 41):
            Uq = U @ Uq
            A = Uq[:2, :2]
            G = A.conj().T @ A
            worst = max(worst, abs(G[0, 1]), abs(G[0, 0] - G[1, 1]))
print(f"  格数 3..10，随机 Haar 硬币，q ≤ 40：A†A 偏离数量矩阵的最大值 {worst:.1e}")
# 三维硬币不成立（对照）
size = 5
C3 = haar(3)
U = np.zeros((3 * size, 3 * size), dtype=complex)
for x in range(size):
    for cin in range(3):
        for cout in range(3):
            xn = (x + (1, 0, -1)[cout]) % size
            U[3 * xn + cout, 3 * x + cin] += C3[cout, cin]
A = np.linalg.matrix_power(U, 6)[:3, :3]
w = np.linalg.eigvalsh(A.conj().T @ A)
print(f"  对照：三维硬币（右移、不动、左移），q = 6 时 A†A 的本征值 {np.round(w, 4)}，不是数量矩阵")

# ------------------------------------------------------------ J
print("\nJ. p = 7 的一般有理硬币 a = 4N/(8N+1)：b(N) = 169N³ + 94N² + 17N + 1")
sq = [N for N in range(1, 2_000_001) if math.isqrt(169 * N ** 3 + 94 * N ** 2 + 17 * N + 1) ** 2 == 169 * N ** 3 + 94 * N ** 2 + 17 * N + 1]
print(f"  N ≤ 2·10^6 中 b(N) 为完全平方的: {sq}")
mp.mp.dps = 200
for N in (1, 2, 3, 5):
    a = mp.mpf(4 * N) / (8 * N + 1)
    phis = [mp.asin(mp.sqrt(a) * mp.sin(2 * mp.pi * k / 7)) for k in (1, 2, 3)]
    b = 169 * N ** 3 + 94 * N ** 2 + 17 * N + 1
    print(f"  N={N}: a={4 * N}/{8 * N + 1}, b={b}, (8N+1) mod 7 = {(8 * N + 1) % 7}，φ_1, φ_2, φ_3, π 的整数关系（系数上限 10^5）: {mp.pslq(phis + [mp.pi], maxcoeff=10 ** 5, maxsteps=10 ** 6)}")
# 周期例：p = 3, a = 1/3
a = 1 / 3
C = np.array([[math.sqrt(a), math.sqrt(1 - a)], [math.sqrt(1 - a), -math.sqrt(a)]])
U = np.zeros((6, 6))
for x in range(3):
    for cin in (0, 1):
        for cout in (0, 1):
            xn = (x + 1) % 3 if cout == 0 else (x - 1) % 3
            U[2 * xn + cout, 2 * x + cin] += C[cout, cin]
print("  周期例：p = 3, a = 1/3 时 ‖U^12 - I‖ =", f"{np.linalg.norm(np.linalg.matrix_power(U, 12) - np.eye(6), 2):.1e}",
      "；p = 3, a = 2/3 时 ‖U^8 - I‖ =", end=" ")
a = 2 / 3
C = np.array([[math.sqrt(a), math.sqrt(1 - a)], [math.sqrt(1 - a), -math.sqrt(a)]])
U = np.zeros((6, 6))
for x in range(3):
    for cin in (0, 1):
        for cout in (0, 1):
            xn = (x + 1) % 3 if cout == 0 else (x - 1) % 3
            U[2 * xn + cout, 2 * x + cin] += C[cout, cin]
print(f"{np.linalg.norm(np.linalg.matrix_power(U, 8) - np.eye(6), 2):.1e}")
# 扰动界：L_a(q) <= (p sqrt(L_half(q)/2) + q |Δα|)²
print("  扰动界 L_a(q) ≤ (p·sqrt(L_{1/2}(q)/2) + q·|Δα|)²，p = 7：", end=" ")
def Ls(p, a, M):
    n = (p - 1) // 2
    k = np.arange(1, n + 1); th = 2 * np.pi * k / p
    phi = np.arcsin(np.sqrt(a) * np.sin(th)); t = np.sqrt((1 - a) / a) * np.tan(phi)
    m = np.arange(1, M + 1)[:, None]; psi = 2 * m * phi
    S = (np.sin(psi / 2) ** 2).sum(1); v = 2 * (np.sin(psi) * t).sum(1)
    return (8 * p * S - 16 * S * S - v * v) / p ** 2
L0 = Ls(7, 0.5, 100000)
worst = -np.inf
for a in (0.5 - 3.717e-4, 0.5 + 1e-4, 0.49, 0.51, 0.5 - 4.626e-5):
    La = Ls(7, a, 100000)
    dal = abs(math.acos(math.sqrt(a)) - math.pi / 4)
    q = 2 * np.arange(1, 100001)
    worst = max(worst, float(np.max(La - (7 * np.sqrt(np.maximum(L0, 0) / 2) + q * dal) ** 2)))
print(f"max(左 - 右) = {worst:+.2e}（应 ≤ 0）")
