# -*- coding: utf-8 -*-
"""一条自由支加一条秩一交叉支：精确门槛以下，F 可以任意接近 1 的一族（m ≤ n）。

B = [I_m | 0]，G = B^T + t Z，Z = sum_{i ≤ ζ} e_{m+i} e_i^T，ζ = min(m, n - m)。
I - W_t 在 H_1 ⊕ H_2 上是 [[I - SWAP, 0], [-t N, I]]。
断言：I - W_t 有 K_b = ζ m + T(m - ζ) = T(m) + ζ(ζ-1)/2 个奇异值 ≤ 2/sqrt(1 + t²)（其中 T(m) 个恰为零）。
所以 R ≥ D - K_b 时 sup F = 1；而 R < R_min = D - T(m) 时 F = 1 取不到，且 p → 0。
另核对：D - R > m² 时 F ≤ 1 - 1/D（秩计数）。
"""
import math
import numpy as np

rng = np.random.default_rng(3)

def Wmat(B, G):
    m, n = B.shape
    return np.einsum('ad,bc->abcd', B, G).reshape(m * n, m * n)

def T(s):
    return s * (s + 1) // 2

def family(m, n, t):
    B = np.zeros((m, n)); B[:m, :m] = np.eye(m)
    Z = np.zeros((n, m)); z = min(m, n - m)
    for i in range(z):
        Z[m + i, i] = 1.0
    return B, B.T + t * Z

print("一族 W_t 的奇异值与截断后的保真度、成功概率")
print("(m,n)  D  R_min=D-T(m)  K_b  D-K_b  D-m² | t: 小于 2/sqrt(1+t²) 的奇异值个数；R = D-K_b 处的 F 与 p")
for (m, n) in [(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (3, 6), (4, 6), (4, 8)]:
    D = m * n; z = min(m, n - m); Kb = z * m + T(m - z)
    assert Kb == T(m) + z * (z - 1) // 2
    row = []
    for t in (10.0, 100.0, 1000.0):
        B, G = family(m, n, t)
        W = Wmat(B, G)
        U, s, Vh = np.linalg.svd(np.eye(D) - W)
        small = int(np.sum(s <= 2 / math.sqrt(1 + t * t) + 1e-12))
        R = D - Kb
        X1 = (U[:, :R] * s[:R]) @ Vh[:R]
        X = X1 + W
        F = abs(np.trace(X)) ** 2 / (D * np.linalg.norm(X) ** 2)
        # 成功概率：输出 λ X/‖X‖ 方向，|λ| = |<X,I>|... 这里按 X = X1 + W 的代价算 p = ‖X‖² / (‖X1‖ + ‖W‖)²
        p = np.linalg.norm(X) ** 2 / (np.linalg.norm(X1) + np.linalg.norm(W)) ** 2
        ratio = f"{p / (1 - F):.3f}" if 1 - F > 1e-10 else "—（F 已为 1）"
        row.append(f"t={t:g}: {small} 个, F={F:.7f}, p={p:.2e}, p/(1-F)={ratio}")
    print(f"({m},{n})  {D}  {D - T(m)}  {Kb}  {D - Kb}  {D - m * m} | " + "； ".join(row))

# 秩计数：D - R > m² 时 ‖I - X1 - W‖_op ≥ 1
print("\n秩计数的核对：随机 (X1, W)，rank X1 = R，D - R > r0²，检查 I - X1 - W 的第 (r0²+1) 个奇异值 ≥ 1")
worst = np.inf
for (m, n, R) in [(2, 3, 1), (2, 4, 3), (3, 4, 2), (2, 5, 5)]:
    D = m * n; r0 = min(m, n)
    for _ in range(2000):
        P = rng.standard_normal((D, R)) + 1j * rng.standard_normal((D, R))
        Q = rng.standard_normal((D, R)) + 1j * rng.standard_normal((D, R))
        B = (rng.standard_normal((m, n)) + 1j * rng.standard_normal((m, n))) * rng.choice([0.1, 1, 10])
        G = rng.standard_normal((n, m)) + 1j * rng.standard_normal((n, m))
        sv = np.linalg.svd(np.eye(D) - P @ Q.conj().T * rng.choice([0.1, 1, 10]) - Wmat(B, G), compute_uv=False)
        worst = min(worst, sv[0])
print(f"  ‖I - X1 - W‖_op 的最小值 {worst:.4f}（应 ≥ 1）")

# 交替投影在门槛以下的值（长一些的迭代）
def crandn(*shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)

def als(m, n, R, iters):
    D = m * n
    Im, In, ID = np.eye(m), np.eye(n), np.eye(D)
    P = crandn(D, R); Q = crandn(D, R); B = crandn(m, n); G = crandn(n, m)
    y = ID.ravel().astype(complex)
    for it in range(iters):
        L = np.hstack([np.kron(ID, Q.conj()), np.einsum('ax,dy,bc->abcdxy', Im, In, G).reshape(D * D, m * n)])
        th = np.linalg.lstsq(L, y, rcond=None)[0]
        P = th[:D * R].reshape(D, R); B = th[D * R:].reshape(m, n)
        L = np.hstack([np.kron(P, ID), np.einsum('ad,bx,cy->abcdxy', B, In, Im).reshape(D * D, n * m)])
        th = np.linalg.lstsq(L, y, rcond=None)[0]
        Qh = th[:R * D].reshape(R, D); Q = Qh.conj().T; G = th[R * D:].reshape(n, m)
    X = P @ Qh + Wmat(B, G)
    return abs(np.trace(X)) ** 2 / (D * np.linalg.norm(X) ** 2), np.linalg.norm(Wmat(B, G)) / np.linalg.norm(X)

print("\n交替投影（1500 步，6 个起点取最大）：", flush=True)
for (m, n, R) in [(3, 3, 2), (2, 3, 2), (3, 4, 2), (2, 4, 4), (2, 4, 3)]:
    res = [als(m, n, R, 1500) for _ in range(6)]
    F, ratio = max(res)
    print(f"  (m,n,R)=({m},{n},{R})，R_min={m * n - T(min(m, n))}: max F = {F:.6f}，此时 ‖W‖/‖X‖ = {ratio:.2f}", flush=True)
