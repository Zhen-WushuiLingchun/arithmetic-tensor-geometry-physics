# -*- coding: utf-8 -*-
"""素数格环上的量子行走：第一阶段（独立推导）的数值与精确核查。

硬币 C(a) = [[√a, √(1-a)], [√(1-a), -√a]]；一步 U = S (1 ⊗ C)。
Fourier 分块 U_k = diag(ω^-k, ω^k) C，本征值 e^{-iφ_k}, -e^{iφ_k}，sin φ_k = √a sin(2πk/p)。
x_k = e^{2iφ_k} 满足 x + 1/x = 2 - a (2 - c_{2k})，c_j = 2 cos(2πj/p)。

A. 回原点概率与硬币初态无关；闭式；L 与 ‖U^q - I‖ 的上下界；奇数步；2p 格。
B. a = 1/2：非代数整数；范数 N(6 + c) = Pell 数；Pell 数何时为平方；
   6 + c_j 的平方类两两不同（用完全分裂素数处的 Legendre 符号作证书）；PSLQ。
C. p = 7，a = 4N/(8N+1)，N = 169(7j+1) - 1。
"""
import math, random
import numpy as np
import mpmath as mp

rng = np.random.default_rng(7)

# ============================================================ A
print("A. 回原点概率")
def step_matrix(size, a):
    C = np.array([[math.sqrt(a), math.sqrt(1 - a)], [math.sqrt(1 - a), -math.sqrt(a)]])
    U = np.zeros((2 * size, 2 * size))
    for x in range(size):
        for cin in (0, 1):
            for cout in (0, 1):
                xn = (x + 1) % size if cout == 0 else (x - 1) % size
                U[2 * xn + cout, 2 * x + cin] += C[cout, cin]
    return U

def angles(p, a):
    k = np.arange(1, (p - 1) // 2 + 1)
    th = 2 * np.pi * k / p
    phi = np.arcsin(np.sqrt(a) * np.sin(th))
    return th, phi

def R_closed(p, a, q):
    """回原点概率的闭式（p 为奇数）。"""
    th, phi = angles(p, a)
    chi = np.pi / 2 + phi
    if q % 2 == 0:
        s = np.cos(q * np.pi / 2) + 2 * np.sum(np.cos(q * chi))
        v = 2 * np.sum(np.sin(q * chi) * np.sqrt(1 - a) * np.sin(th) / np.cos(phi))
        return (s * s + v * v) / p ** 2
    w = np.sin(q * np.pi / 2) + 2 * np.sum(np.sin(q * chi) * np.cos(th) / np.cos(phi))
    return w * w / p ** 2

def c_odd(p, a):
    th, phi = angles(p, a)
    return 1 - ((1 + 2 * np.sum(np.abs(np.cos(th)) / np.cos(phi))) / p) ** 2

stats = dict(spread=0.0, mixed=0.0, closed=0.0, up=-np.inf, low=-np.inf, odd=np.inf, oddbound=-np.inf, eps_odd=np.inf)
for p in (3, 5, 7, 11, 13):
    for a in (0.5, float(rng.uniform(0.05, 0.95)), 672 / 1345):
        U = step_matrix(p, a)
        Uq = np.eye(2 * p)
        vs = [rng.standard_normal(2) + 1j * rng.standard_normal(2) for _ in range(4)]
        vs = [v / np.linalg.norm(v) for v in vs]
        lam = rng.dirichlet([1, 1, 1, 1])
        for q in range(1, 81):
            Uq = U @ Uq
            Rs = [np.linalg.norm(Uq[:2, :2] @ v) ** 2 for v in vs]
            stats['spread'] = max(stats['spread'], max(Rs) - min(Rs))
            rho = sum(l * np.outer(v, v.conj()) for l, v in zip(lam, vs))
            Rmix = np.trace(Uq[:2, :2] @ rho @ Uq[:2, :2].conj().T).real
            stats['mixed'] = max(stats['mixed'], abs(Rmix - Rs[0]))
            stats['closed'] = max(stats['closed'], abs(Rs[0] - R_closed(p, a, q)))
            L = 1 - Rs[0]
            eps = np.linalg.norm(Uq - np.eye(2 * p), 2)
            if q % 2 == 0:
                stats['up'] = max(stats['up'], L - eps ** 2)
                stats['low'] = max(stats['low'], eps ** 2 / p ** 2 - L)
            else:
                stats['odd'] = min(stats['odd'], L)
                stats['oddbound'] = max(stats['oddbound'], c_odd(p, a) - L)
                stats['eps_odd'] = min(stats['eps_odd'], eps)
print(f"  p ∈ {{3,5,7,11,13}}，三种 a，q ≤ 80，四个随机硬币初态和一个随机混态：")
print(f"  不同初态的回归概率之差，最大 {stats['spread']:.1e}；混态与纯态之差 {stats['mixed']:.1e}")
print(f"  与闭式之差，最大 {stats['closed']:.1e}")
print(f"  偶数步：max (L - ε²) = {stats['up']:+.2e}；max (ε²/p² - L) = {stats['low']:+.2e}")
print(f"  奇数步：min L = {stats['odd']:.4f}；max (c_odd - L) = {stats['oddbound']:+.2e}；min ‖U^q - I‖ = {stats['eps_odd']:.6f}")
# 奇数步的下界，长时间
for p, a in ((3, 0.5), (5, 0.5), (7, 0.5), (7, 672 / 1345), (11, 0.3)):
    m = min(1 - R_closed(p, a, q) for q in range(1, 200001, 2))
    print(f"  p={p}, a={a:.4f}: 奇数 q ≤ 2·10^5 上 min L = {m:.6f}；下界 c_odd = {c_odd(p, a):.6f}")
# 2p 格
dev_even = 0.0; dev_odd = 0.0
for p in (3, 5, 7):
    for a in (0.5, 0.3):
        U1 = step_matrix(p, a); U2 = step_matrix(2 * p, a)
        A1 = np.eye(2 * p); A2 = np.eye(4 * p)
        for q in range(1, 61):
            A1 = U1 @ A1; A2 = U2 @ A2
            R1 = np.linalg.norm(A1[:2, 0]) ** 2; R2 = np.linalg.norm(A2[:2, 0]) ** 2
            if q % 2 == 0:
                dev_even = max(dev_even, abs(R1 - R2))
            else:
                dev_odd = max(dev_odd, R2)
print(f"  2p 格：偶数步与 p 格的回归概率之差，最大 {dev_even:.1e}；奇数步的回归概率，最大 {dev_odd:.1e}")

# ============================================================ B
print("\nB. a = 1/2")
def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]

def minpoly_2cos(p):
    """m_p(t) = prod_{j=1}^{n} (t - 2cos(2πj/p))，升幂整系数。"""
    n = (p - 1) // 2
    Vprev, V = [2], [0, 1]
    acc = [1]
    for _ in range(n):
        acc = [(acc[i] if i < len(acc) else 0) + (V[i] if i < len(V) else 0) for i in range(max(len(acc), len(V)))]
        tV = [0] + V
        Vprev, V = V, [tV[i] - (Vprev[i] if i < len(Vprev) else 0) for i in range(len(tV))]
    return acc

def R_poly(p):
    """R_p(x) = prod_j (2x² - (2 + c_j) x + 2) = x^n m_p(2(x + 1/x) - 2)，升幂整系数。"""
    n = (p - 1) // 2
    m = minpoly_2cos(p)
    cur = [0] * (2 * n + 3)                      # 指数 -n-1 .. n+1，下标偏移 n+1
    for coef in reversed(m):
        new = [0] * (2 * n + 3)
        for e in range(1, 2 * n + 2):
            new[e] = 2 * cur[e - 1] - 2 * cur[e] + 2 * cur[e + 1]
        new[n + 1] += coef
        cur = new
    return cur[1:2 * n + 2]

def pell(nmax):
    P = [0, 1]
    for _ in range(nmax - 1):
        P.append(2 * P[-1] + P[-2])
    return P

print("  R_7(x) =", R_poly(7), "（旧文档里的 p_7）")
PR = primes_upto(500)[1:]
Pell = pell(520)
bad_int = []; bad_norm = []
for p in PR:
    n = (p - 1) // 2
    R = R_poly(p)
    ok = (R[-1] == 2 ** n and R[0] == 2 ** n and R[n] % 2 == 1 and all(R[i] % 2 == 0 for i in range(2 * n + 1) if i != n)
          and R == R[::-1])
    if not ok:
        bad_int.append(p)
    m = minpoly_2cos(p)
    norm = (-1) ** n * sum(c * (-6) ** i for i, c in enumerate(m))
    if norm != Pell[p]:
        bad_norm.append(p)
print(f"  奇素数 p ≤ 500（{len(PR)} 个）：R_p 首项与常数项为 2^n、模 2 同余于 x^n、回文，不满足的 p: {bad_int}")
print(f"  N_(K/Q)(6 + c) = P_p（Pell 数）不成立的 p: {bad_norm}")
# Pell 数是否为平方
Pbig = pell(20000)
sq_all = [n for n in range(0, 5001) if math.isqrt(Pbig[n]) ** 2 == Pbig[n]]
sq_pr = [p for p in primes_upto(20000) if math.isqrt(Pbig[p]) ** 2 == Pbig[p]]
print(f"  P_n 为完全平方的 n ≤ 5000: {sq_all}；素数 p ≤ 20000 中 P_p 为平方的: {sq_pr}（P_7 = {Pbig[7]}）")
# Ljunggren 方程 X² + 1 = 2Y⁴ 的小解
sols = [(math.isqrt(2 * y ** 4 - 1), y) for y in range(1, 200001) if math.isqrt(2 * y ** 4 - 1) ** 2 == 2 * y ** 4 - 1]
print(f"  X² + 1 = 2Y⁴ 在 Y ≤ 2·10^5 内的正整数解: {sols}")

# 平方类：在完全分裂素数处的 Legendre 符号
def split_data(p, count, start=1):
    """返回若干 (l, g)：l ≡ 1 mod p 为素数，g 是模 l 的 p 阶元。"""
    out = []; k = start
    while len(out) < count:
        l = 2 * k * p + 1; k += 1
        if l < 3 or any(l % r == 0 for r in range(3, int(l ** 0.5) + 1, 2)) or l % 2 == 0:
            continue
        h = 2
        while pow(h, (l - 1) // p, l) == 1:
            h += 1
        out.append((l, pow(h, (l - 1) // p, l)))
    return out

def sign_vectors(p, elems_fn, nprimes=40):
    """elems_fn(c_list, l) 给出各共轭元模 l 的值；返回每个共轭的符号串（遇到 0 的素数跳过）。"""
    n = (p - 1) // 2
    rows = [[] for _ in range(n)]
    for l, g in split_data(p, nprimes):
        cs = [(pow(g, j, l) + pow(g, l - 1 - j, l)) % l for j in range(1, n + 1)]
        vals = elems_fn(cs, l)
        if any(v % l == 0 for v in vals):
            continue
        for j, v in enumerate(vals):
            rows[j].append(1 if pow(v, (l - 1) // 2, l) == 1 else -1)
    return rows

not_sep = []
for p in primes_upto(300)[1:]:
    rows = sign_vectors(p, lambda cs, l: [(6 + c) % l for c in cs])
    if len(set(map(tuple, rows))) != len(rows):
        not_sep.append((p, len(set(map(tuple, rows)))))
print(f"  奇素数 p ≤ 300：6 + c_j 的符号串没有两两分开的 (p, 不同串的个数): {not_sep}")

# p = 7：显式平方根与关系
mp.mp.dps = 60
c7 = [2 * mp.cos(2 * mp.pi * j / 7) for j in (1, 2, 3)]
for (i, j) in ((0, 1), (0, 2), (1, 2)):
    g = mp.sqrt((6 + c7[i]) * (6 + c7[j]))
    rel = mp.pslq([g, 1, c7[0], c7[0] ** 2], maxcoeff=1000)
    print(f"  p=7: sqrt((6+c_{i+1})(6+c_{j+1})) 与 1, c_1, c_1² 的整数关系: {rel}")
u = (-3 + 1j * mp.sqrt(7)) / 4
zeta = mp.exp(2j * mp.pi / 7)
for k in (1, 2, 3):
    phi = mp.asin(mp.sin(2 * mp.pi * k / 7) / mp.sqrt(2))
    x = mp.exp(2j * phi)
    best = min(((abs(x - zeta ** e * u ** s), e, s) for e in range(7) for s in (1, -1)), key=lambda t: t[0])
    print(f"  p=7: x_{k} = ζ^{best[1]} · u^{best[2]}，偏差 {mp.nstr(best[0], 3)}（u = (-3 + i√7)/4）")

# PSLQ：角度之间的整数关系
print("  PSLQ（200 位，系数上限 10^4）：φ_1..φ_n 与 π 的整数关系")
mp.mp.dps = 200
for p in (3, 5, 7, 11, 13, 17):
    n = (p - 1) // 2
    phis = [mp.asin(mp.sin(2 * mp.pi * k / p) / mp.sqrt(2)) for k in range(1, n + 1)]
    rel = mp.pslq(phis + [mp.pi], maxcoeff=10 ** 4, maxsteps=10 ** 6)
    extra = ""
    if p == 7:
        extra = "；两两: " + str([mp.pslq([phis[i], phis[j], mp.pi], maxcoeff=10 ** 4, maxsteps=10 ** 6) for i, j in ((0, 1), (0, 2), (1, 2))])
    print(f"    p={p}: {rel}{extra}")

# ============================================================ C
print("\nC. p = 7，a = 4N/(8N+1)，N = 169(7j+1) - 1")
def v_p(n, p):
    k = 0
    while n % p == 0:
        n //= p; k += 1
    return k
mp.mp.dps = 80
rows_out = []
all_ok = True
for j in range(0, 41):
    N = 169 * (7 * j + 1) - 1
    b = 169 * N ** 3 + 94 * N ** 2 + 17 * N + 1
    prod = mp.fprod(N * (6 + 2 * mp.cos(2 * mp.pi * t / 7)) + 1 for t in (1, 2, 3))
    rows = sign_vectors(7, lambda cs, l, N=N: [(N * (6 + c) + 1) % l for c in cs], nprimes=60)
    distinct = len(set(map(tuple, rows)))
    ok = (abs(prod - b) / b < mp.mpf(10) ** (-60)) and v_p(b, 13) == 1 and math.gcd(8 * N + 1, 7) == 1 and distinct == 3 and N % 7 == 0 and (N + 1) % 169 == 0
    all_ok &= ok
    if j < 4:
        rows_out.append((j, N, 8 * N + 1, b, v_p(b, 13), distinct))
for r in rows_out:
    print(f"  j={r[0]}: N={r[1]}, 8N+1={r[2]}, 范数 169N³+94N²+17N+1={r[3]}, v_13={r[4]}, 不同的符号串 {r[5]} 个")
print(f"  j = 0..40 全部满足：范数公式、v_13 = 1、7 ∤ 8N+1、三个共轭的平方类两两不同: {all_ok}")
print("  范数模 13 的根：N ≡", [t for t in range(13) if (94 * t * t + 17 * t + 1) % 13 == 0], "(mod 13)；N ≡ -1 (mod 169) 时范数 ≡",
      (169 * (-1) ** 3 + 94 - 17 + 1) % 169, "(mod 169)")
mp.mp.dps = 200
for N in (168, 1351):
    a = mp.mpf(4 * N) / (8 * N + 1)
    phis = [mp.asin(mp.sqrt(a) * mp.sin(2 * mp.pi * k / 7)) for k in (1, 2, 3)]
    print(f"  N={N}: φ_1, φ_2, φ_3, π 的整数关系（系数上限 10^5）: {mp.pslq(phis + [mp.pi], maxcoeff=10 ** 5, maxsteps=10 ** 6)}")
