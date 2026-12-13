# -*- coding: utf-8 -*-
"""一条自由支加一条秩一交叉支：门槛以下的最大保真度（只作数值参考）。

X = P Q^† + W(B, G)，P、Q 为 D×R，W_{ab,cd} = B_{ad} G_{bc}。
F = |<I, X>|² / (D ‖X‖²)。X 对 (P, B) 线性，对 (Q^†, G) 也线性，所以做两块交替投影：
固定一块时，最优的另一块是 I 在对应线性子空间上的正交投影，F 单调不减。
R = 1 时应回到上一题的结果 min(m,2) min(n,2)/(mn)。
下界（正文 §1.5 (d)）：m ≠ n 且 k = R_min - R ≤ D - r0² 时 F ≥ 1 - k/D；m = n 时 F ≥ (D - 2k)²/D²。
"""
import numpy as np

rng = np.random.default_rng(8)

def crandn(*shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)

def Wmat(B, G):
    m, n = B.shape
    return np.einsum('ad,bc->abcd', B, G).reshape(m * n, m * n)

def als(m, n, R, iters=400):
    D = m * n
    Im, In, ID = np.eye(m), np.eye(n), np.eye(D)
    P = crandn(D, R); Q = crandn(D, R); B = crandn(m, n); G = crandn(n, m)
    y = ID.ravel().astype(complex)
    Fold = 0.0
    for it in range(iters):
        L = np.hstack([np.kron(ID, Q.conj()), np.einsum('ax,dy,bc->abcdxy', Im, In, G).reshape(D * D, m * n)])
        th = np.linalg.lstsq(L, y, rcond=None)[0]
        P = th[:D * R].reshape(D, R); B = th[D * R:].reshape(m, n)
        L = np.hstack([np.kron(P, ID), np.einsum('ad,bx,cy->abcdxy', B, In, Im).reshape(D * D, n * m)])
        th = np.linalg.lstsq(L, y, rcond=None)[0]
        Qh = th[:R * D].reshape(R, D); Q = Qh.conj().T; G = th[R * D:].reshape(n, m)
        X = P @ Qh + Wmat(B, G)
        F = abs(np.trace(X)) ** 2 / (D * np.linalg.norm(X) ** 2)
        if it > 40 and F - Fold < 1e-12:
            break
        Fold = F
    return F

def T(s):
    return s * (s + 1) // 2

print("门槛以下的最大保真度（两块交替投影，24 个起点取最大）")
print("(m,n)  D  R_min | R: 数值 max F（简单下界）")
for (m, n) in [(2, 2), (2, 3), (3, 3), (2, 4), (3, 4)]:
    D = m * n; r0 = min(m, n); Rmin = D - T(r0)
    row = []
    for R in range(1, Rmin + 1):
        best = max(als(m, n, R) for _ in range(24))
        k = Rmin - R
        if k == 0:
            lb = 1.0
        elif k <= D - r0 * r0:
            lb = 1 - k / D
        elif m == n:
            lb = (D - 2 * k) ** 2 / D ** 2
        else:
            lb = float('nan')
        row.append(f"R={R}: {best:.6f}（{lb:.4f}）")
    print(f"({m},{n})  {D}  {Rmin}    | " + "； ".join(row) + f" ｜ R=1 的上一题公式 {min(m, 2) * min(n, 2) / D:.6f}")
