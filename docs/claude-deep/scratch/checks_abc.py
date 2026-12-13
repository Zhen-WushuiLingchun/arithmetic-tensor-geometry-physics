# -*- coding: utf-8 -*-
"""补充核查。
(1) N=3,5,7 的 Hadamard 行走：记录误差的标度指数应为 -1/d，d = 独立相位数 (1,2,3)。
(2) 附录 A：平面上 Gaussian cut 积分的精确角度积分；核对原方案的四 qubit 正方形算例、
    三角形 GHZ、三线段直和反例。
(3) 附录 B：两格点 rank-one 的最大项与 n ln(1+e^{-z}) 的差不超过 ln(n+1)；
    三格点费米扇区的割积分与定理值 (3/2) ln 2 的比较；小 n 时割秩的暴力核对。
"""
import itertools
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 40

# ---------------- (1) 不同 N 的标度 ----------------
def records_for(N, t_max):
    ks = range(1, (N - 1) // 2 + 1)
    th = [mp.asin(mp.sin(2 * mp.pi * k / N) / mp.sqrt(2)) for k in ks]
    a = np.array([float(x / (2 * mp.pi)) for x in th])
    best, recs = 10.0, []
    chunk = 4_000_000
    for start in range(2, t_max + 1, 2 * chunk):
        t = np.arange(start, min(start + 2 * chunk, t_max + 1), 2, dtype=np.float64)
        d = np.zeros_like(t)
        for ai in a:
            f = t * ai
            d = np.maximum(d, np.abs(f - np.rint(f)))
        run = np.minimum.accumulate(d)
        for i in np.nonzero(d == run)[0]:
            e = 2 * math.sin(math.pi * d[i])
            if e < best:
                best = e
                recs.append((int(t[i]), e))
    return recs

print("(1) Hadamard 行走在 N 环上的记录误差标度")
for N, tmax in ((3, 40_000_000), (5, 200_000_000), (7, 200_000_000)):
    recs = [r for r in records_for(N, tmax) if r[0] >= 20]
    lt, le = np.log([r[0] for r in recs]), np.log([r[1] for r in recs])
    s, _ = np.polyfit(lt, le, 1)
    d = (N - 1) // 2
    last = recs[-1]
    print(f"  N={N}: 相位数 d={d}, 记录点 {len(recs)} 个, 拟合斜率 {s:.3f} (预期 {-1/d:.3f}), "
          f"最后记录 t={last[0]}, eps={last[1]:.3e}, eps*t^(1/d)={last[1]*last[0]**(1/d):.3f}")

# ---------------- (2) 平面 Gaussian cut 积分 ----------------
def cut_integral_plane(points, logrank, n_theta=200000):
    """H = (pi/2) * mean_theta I(theta)，I(theta)=∫ logrank({j: u·x_j > t}) dt。
    对 theta 用等距求和（被积函数分段光滑、周期，误差 ~1/n^2）。"""
    pts = np.asarray(points, float)
    n = len(pts)
    total = 0.0
    thetas = (np.arange(n_theta) + 0.5) * (2 * math.pi / n_theta)
    cache = {}
    for th in thetas:
        u = pts @ np.array([math.cos(th), math.sin(th)])
        order = np.argsort(-u)
        val = 0.0
        S = 0
        for a in range(n - 1):
            S |= 1 << int(order[a])
            if S not in cache:
                cache[S] = logrank(S)
            val += (u[order[a]] - u[order[a + 1]]) * cache[S]
        total += val
    return (math.pi / 2) * total / n_theta

def code_logrank(gen_rows, n, p=2):
    """T_C 的割秩对数（以 2 为底）：(rank G_S + rank G_{S^c} - k) log2 p。"""
    G = np.array(gen_rows, dtype=int) % p
    k = rank_mod_p(G, p)
    def f(S):
        cols = [j for j in range(n) if S >> j & 1]
        colsc = [j for j in range(n) if not S >> j & 1]
        return (rank_mod_p(G[:, cols], p) + rank_mod_p(G[:, colsc], p) - k) * math.log2(p)
    return f

def rank_mod_p(A, p):
    A = np.array(A, dtype=int) % p
    if A.size == 0:
        return 0
    r = 0
    rows, cols = A.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i, c] % p), None)
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), -1, p)
        A[r] = (A[r] * inv) % p
        for i in range(rows):
            if i != r and A[i, c] % p:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
        if r == rows:
            break
    return r

print("\n(2) 附录 A 的平面算例")
tri = [(0, 0), (1, 0), (0.5, math.sqrt(3) / 2)]
print("  单位正三角形上 GHZ(一个共享比特):", round(cut_integral_plane(tri, code_logrank([[1, 1, 1]], 3)), 6), " 预期 1.5")
sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
# 原方案示范 B：C = {(a,b,a,a+b)}；对角 Bell 对 Φ13 Φ24：C' = {(a,b,a,b)}
hC = cut_integral_plane(sq, code_logrank([[1, 0, 1, 1], [0, 1, 0, 1]], 4))
hB = cut_integral_plane(sq, code_logrank([[1, 0, 1, 0], [0, 1, 0, 1]], 4))
print(f"  单位正方形: H(C={{(a,b,a,a+b)}})={hC:.6f}, H(Φ13Φ24)={hB:.6f}, 2√2={2*math.sqrt(2):.6f}")
# 相邻 Bell 对 Φ12 Φ34 与 GHZ_4
print("  单位正方形: H(Φ12Φ34)=", round(cut_integral_plane(sq, code_logrank([[1, 1, 0, 0], [0, 0, 1, 1]], 4)), 6),
      " GHZ_4=", round(cut_integral_plane(sq, code_logrank([[1, 1, 1, 1]], 4)), 6), "(半周长 2)")
# 直和反例：0,1,2 三点，两段 d 维线的直和，各阈值区间秩为 d+1
for d in (2, 16, 1024):
    print(f"  直线 0,1,2 上两段 {d} 维线的直和: 割积分 = {2*math.log2(d+1):.3f}, "
          f"谱泛函上界 max+δ·log2 = {math.log2(d)+2:.3f}")

# ---------------- (3) 附录 B ----------------
print("\n(3) 附录 B")
for n in (10, 100, 1000):
    for z in (-1.0, 0.0, 2.0):
        mx = max(math.lgamma(n + 1) - math.lgamma(a + 1) - math.lgamma(n - a + 1) - a * z for a in range(n + 1))
        tot = n * math.log1p(math.exp(-z))
        assert 0 <= tot - mx <= math.log(n + 1) + 1e-9
    print(f"  n={n}: 0 <= n ln(1+e^-z) - max_a[ln C(n,a) - a z] <= ln(n+1) 成立 (z=-1,0,2)")

h2 = lambda q: -q * math.log2(q) - (1 - q) * math.log2(1 - q)
print(f"  三格点 rank-one、单位正三角形、均衡扇区 k=(n/3,n/3,n/3)：")
print(f"    割积分/n = (1/2)*3*h(1/3) = {1.5*h2(1/3):.4f} bit；定理 B.1 的值 = W(三角形) = 1.5 bit")

# 小 n 暴力核对：扇区张量 Σ ± e_{S1}⊗e_{S2}⊗e_{S3} 的三个割秩 = C(n,k_i)
def sector_tensor(n, k):
    idx = [list(itertools.combinations(range(n), ki)) for ki in k]
    pos = [{s: i for i, s in enumerate(lst)} for lst in idx]
    T = np.zeros([len(l) for l in idx])
    for S1 in idx[0]:
        rest = [j for j in range(n) if j not in S1]
        for S2 in itertools.combinations(rest, k[1]):
            S3 = tuple(j for j in rest if j not in S2)
            perm = list(S1) + list(S2) + list(S3)
            sign = 1
            for i in range(n):
                for j in range(i + 1, n):
                    if perm[i] > perm[j]:
                        sign = -sign
            T[pos[0][S1], pos[1][S2], pos[2][S3]] = sign
    return T

for n, k in ((3, (1, 1, 1)), (6, (2, 2, 2)), (6, (3, 2, 1))):
    T = sector_tensor(n, k)
    ranks = [np.linalg.matrix_rank(np.moveaxis(T, i, 0).reshape(T.shape[i], -1)) for i in range(3)]
    print(f"    n={n}, k={k}: 割秩 {ranks}，C(n,k_i) = {[math.comb(n, ki) for ki in k]}")
T = sector_tensor(3, (1, 1, 1))
print("    n=3, k=(1,1,1) 的扇区张量就是 3 阶行列式张量 ε_ijk：", np.allclose(T, np.array(
    [[[(i - j) * (j - k) * (k - i) / 2 for k in range(3)] for j in range(3)] for i in range(3)])))
