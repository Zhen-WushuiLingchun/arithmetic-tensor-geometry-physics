# -*- coding: utf-8 -*-
"""第 10 项第一阶段：递推构造与递推门槛 κ(m,n) 的检验。

κ(m,n) = m²                         (n ≥ 2m)
       = m(n-m) + κ(2m-n, m)        (m < n < 2m)
       = m(m+1)/2                   (n = m)
"""
import math, sys, time
import numpy as np
from relay_border_opt import build_W, tau2_grad, inf_tau2

def kappa(m, n):
    if m <= 0:
        return 0
    if n >= 2 * m:
        return m * m
    if n == m:
        return m * (m + 1) // 2
    return m * (n - m) + kappa(2 * m - n, m)

def kappa_closed(m, n):
    z = n - m
    if z == 0:
        return m * (m + 1) // 2
    q = (m - 1) // z; r = m - q * z                # m = q ζ + r，0 < r ≤ ζ
    return z * (q * m - z * q * (q - 1) // 2) + r * r

def rec_family(m, n, ts, delta=1.0, level=0):
    """返回 (B, G)。ts[level] 是这一层的大参数，外层应远大于内层。"""
    t = ts[level]
    if n >= 2 * m:
        B = np.zeros((m, n)); B[:, :m] = np.eye(m)
        G = np.zeros((n, m)); G[:m, :] = np.eye(m); G[m:2 * m, :] = t * np.eye(m)
        return B, G
    z = n - m
    if z == 0:
        return np.eye(m), np.eye(m)
    Bs, Gs = rec_family(m - z, m, ts, delta, level + 1)       # Bs: (m-z)×m，Gs: m×(m-z)
    # b 的上面 z 行：Bs 行空间的正交补
    Q, _ = np.linalg.qr(Bs.T, mode='complete')
    E = Q[:, m - z:].T
    b = np.vstack([delta * E, Bs])
    G1 = np.zeros((m, m)); G1[:, z:] = Gs
    B = np.zeros((m, n)); B[:, :m] = b
    G = np.zeros((n, m)); G[:m, :] = G1
    for i in range(z):
        G[m + i, i] = t
    return B, G

if __name__ == "__main__":
    t0 = time.time()
    print("一、κ 的递推与闭式一致:", all(kappa(m, n) == kappa_closed(m, n) for m in range(1, 30) for n in range(m, 70)))
    print("二、递推构造：I - W 的奇异值里小于 1e-2 的个数（应为 κ），以及第 κ+1 小的奇异值")
    for (m, n) in [(2, 3), (3, 4), (3, 5), (4, 5), (4, 6), (4, 7), (5, 6), (5, 7), (5, 8), (5, 9), (6, 8), (6, 9), (7, 9), (7, 10)]:
        z = n - m; depth = 0; mm, nn = m, n
        while mm < nn < 2 * mm:
            mm, nn = 2 * mm - nn, mm; depth += 1
        ts = [10.0 ** (3 + 3 * (depth - l)) for l in range(depth + 1)]      # 外层最大
        B, G = rec_family(m, n, ts)
        s = np.linalg.svd(np.eye(m * n) - build_W(B, G), compute_uv=False)[::-1]
        k = kappa(m, n); simple = m * (m + 1) // 2 + min(m, z) * (min(m, z) - 1) // 2
        print(f"  ({m},{n}) D={m * n}: κ = {k}（旧式 T(m)+C(ζ,2) = {simple}，精确 T(m) = {m * (m + 1) // 2}，秩界 m² = {m * m}）；小奇异值个数 {int(np.sum(s < 1e-2))}；σ_κ = {s[k - 1]:.1e}，σ_(κ+1) = {s[k]:.3f}")
    if len(sys.argv) > 1 and sys.argv[1] == "opt":
        print("三、多一个方向：K = κ + 1 时随机起点的 inf tau2（最小三个值）与 |W|；以及 K = κ 时的对照")
        for (m, n, st) in [(3, 5, 12), (4, 6, 16), (4, 7, 10), (5, 7, 8), (5, 8, 6)]:
            D = m * n; k = kappa(m, n)
            f1, nw, vals, _ = inf_tau2(m, n, D - k - 1, starts=st, maxiter=4000, seed=7 * m + n)
            f0, nw0, vals0, _ = inf_tau2(m, n, D - k, starts=st, maxiter=4000, seed=7 * m + n)
            print(f"  ({m},{n}) κ={k}: K=κ+1 → {vals[0]:.4f}, {vals[1]:.4f}, {vals[2]:.4f}（|W| = {nw:.0f}）； K=κ → {vals0[0]:.4f}, {vals0[1]:.4f}, {vals0[2]:.4f}（|W| = {nw0:.0f}）   [{time.time() - t0:.0f}s]", flush=True)
