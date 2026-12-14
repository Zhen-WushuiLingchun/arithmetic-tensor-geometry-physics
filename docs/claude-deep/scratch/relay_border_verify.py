# -*- coding: utf-8 -*-
"""第 10 项第一阶段：Fable 亲自做的验算（V1 中性子空间定理，V2 递推构造，V3 斜率族，V4 不等式）。"""
import sys, time, math
import numpy as np
import scipy.linalg as sla
from relay_border_opt import build_W

def kappa(m, n):
    z = n - m
    if z == 0:
        return m * (m + 1) // 2
    q = (m - 1) // z; r = m - q * z
    assert (m * n - r * (z - r)) % 2 == 0
    return (m * n - r * (z - r)) // 2

def kappa_rec(m, n):
    if n >= 2 * m: return m * m
    if n == m: return m * (m + 1) // 2
    return m * (n - m) + kappa_rec(2 * m - n, m)

def null_space(M, tol=1e-10):
    u, s, vh = np.linalg.svd(M, full_matrices=True)
    rank = int(np.sum(s > tol * max(1.0, s[0] if len(s) else 1.0)))
    return vh[rank:].conj().T

def orth_against(V, basis):
    """把 V 的列对 basis（正交列）正交化后取正交基。"""
    if basis.shape[1] > 0:
        V = V - basis @ (basis.conj().T @ V)
    u, s, _ = np.linalg.svd(V, full_matrices=False)
    return u[:, s > 1e-10 * max(1.0, s[0] if len(s) else 1.0)]

def pad(basis, k, dim, rng):
    """把正交列 basis 补到恰好 k 列（随机补）。"""
    while basis.shape[1] < k:
        v = rng.standard_normal((dim, 1)) + 1j * rng.standard_normal((dim, 1))
        w = orth_against(v, basis)
        basis = np.hstack([basis, w[:, :1]])
    return basis

def neutral_blocks(B, G, rng):
    """返回 (QA, ZC, Ablocks, Cblocks)：块旗标，使 B' = QA^† B ZC、G' = ZC^† G QA 有所需零型。"""
    m, n = B.shape; z = n - m
    if z == 0:
        AA, BB, Q, Z = sla.qz(B, G.conj().T, output='complex')   # B = Q AA Z^†, G^† = Q BB Z^†
        return Q, Z, [1] * m, [1] * m
    q = (m - 1) // z; r = m - q * z
    Gd = G.conj().T
    Cb = np.zeros((n, 0), complex); Ab = np.zeros((m, 0), complex)
    Ablocks, Cblocks = [], []
    for k in range(1, q + 2):
        # C_k：在 B^{-1}(A_{k-1}) 里、与 C_{k-1} 正交，取 z 维
        PAperp = np.eye(m) - Ab @ Ab.conj().T
        pre = null_space(PAperp @ B)
        new = orth_against(pre, Cb)[:, :z]
        assert new.shape[1] == z
        Cb = np.hstack([Cb, new]); Cblocks.append(z)
        if k <= q:
            add = orth_against(Gd @ new, Ab)
            Ab2 = np.hstack([Ab, add]); assert Ab2.shape[1] <= k * z
            Ab = pad(Ab2, k * z, m, rng); Ablocks.append(z)
    Ab = pad(Ab, m, m, rng); Ablocks.append(r)
    Cb = pad(Cb, n, n, rng); Cblocks.append(r)
    return Ab, Cb, Ablocks, Cblocks

def check_neutral(m, n, rng, scale):
    B = scale * (rng.standard_normal((m, n)) + 1j * rng.standard_normal((m, n)))
    G = (rng.standard_normal((n, m)) + 1j * rng.standard_normal((n, m))) / scale ** 0.5
    QA, ZC, Ab, Cb = neutral_blocks(B, G, rng)
    Bp = QA.conj().T @ B @ ZC; Gp = ZC.conj().T @ G @ QA
    al = np.repeat(np.arange(1, len(Ab) + 1), Ab); ga = np.repeat(np.arange(1, len(Cb) + 1), Cb)
    if n == m:
        mask = (al[:, None] > ga[None, :])
    else:
        mask = (al[:, None] >= ga[None, :])
    Wp = build_W(Bp, Gp)
    idx = np.flatnonzero(mask.reshape(-1))
    leak = np.abs(Wp[np.ix_(idx, idx)]).max() if len(idx) else 0.0
    s = np.linalg.svd(np.eye(m * n) - build_W(B, G), compute_uv=False)
    return len(idx), leak / max(1.0, np.abs(Wp).max()), int(np.sum(s >= 1 - 1e-9)), int(np.sum(s < 1 - 1e-9))

if __name__ == "__main__":
    t0 = time.time(); rng = np.random.default_rng(20261214)
    print("V0 κ 的闭式与递推一致:", all(kappa(m, n) == kappa_rec(m, n) for m in range(1, 40) for n in range(m, 100)))
    print("V1 中性子空间：dim Z 应为 D-κ；W 在 Z×Z 上的最大矩阵元（相对）应为 0；I-W 的奇异值 ≥1 的个数应 ≥ D-κ")
    sizes = [(2, 2), (3, 3), (4, 4), (5, 5), (2, 3), (3, 4), (4, 5), (2, 4), (2, 5), (3, 5), (3, 6), (4, 6), (4, 7), (5, 7), (5, 8), (6, 8), (6, 9), (7, 10), (3, 8)]
    for (m, n) in sizes:
        D = m * n; k = kappa(m, n); worst_leak = 0.0; min_ge = D; max_lt = 0; dims = set()
        for trial in range(40):
            dz, leak, ge1, lt1 = check_neutral(m, n, rng, scale=10 ** rng.uniform(-1.5, 1.5))
            dims.add(dz); worst_leak = max(worst_leak, leak); min_ge = min(min_ge, ge1); max_lt = max(max_lt, lt1)
        print(f"  ({m},{n}) D={D} κ={k} D-κ={D-k}: dim Z = {sorted(dims)}，泄漏 {worst_leak:.1e}，40 个随机 W 中 #(σ≥1) 的最小值 {min_ge}，#(σ<1) 的最大值 {max_lt}")
    print(f"   [{time.time()-t0:.0f}s]")

    print("V3 斜率族 B = [r I | t b]，G = [I;0]，H 取 I - W 的秩 R 截断：p/(1-F)，与 n²/(4(m²-1)) 对照（r = 1/m 时）")
    def ratio(m, n, r, t):
        D = m * n; R = m * (n - m)
        B = np.zeros((m, n)); B[:, :m] = r * np.eye(m); B[:, m:2 * m] = t * np.eye(m)
        G = np.zeros((n, m)); G[:m, :] = np.eye(m)
        W = build_W(B, G)
        U, s, Vh = np.linalg.svd(np.eye(D) - W)
        H = (U[:, :R] * s[:R]) @ Vh[:R]
        M = H + W
        F = abs(np.trace(M)) ** 2 / (D * np.linalg.norm(M) ** 2)
        p = np.linalg.norm(M) ** 2 / (np.linalg.norm(H) + np.linalg.norm(W)) ** 2
        return p / (1 - F), 1 - F
    for (m, n) in [(2, 4), (2, 5), (3, 6), (3, 7)]:
        target = n * n / (4 * (m * m - 1))
        vals = [ratio(m, n, 1.0 / m, t) for t in (10.0, 100.0, 1000.0)]
        scan = [(r, ratio(m, n, r, 1000.0)[0]) for r in (0.0, 0.5 / m, 0.9 / m, 1.0 / m, 1.1 / m, 2.0 / m, 1.0)]
        print(f"  ({m},{n}): r=1/m，t=10,100,1000 → " + ", ".join(f"{v[0]:.6f} (ε={v[1]:.1e})" for v in vals) + f"；预测 {target:.6f}")
        print("      t=1000 时对 r 扫描: " + ", ".join(f"r={r:.3f}: {v:.5f}" for r, v in scan) + f"；r=1 的预测 n²/(8m(m-1)) = {n*n/(8*m*(m-1)):.5f}")

    print("V4 不等式 Ubar*(Σ_j sqrt(U - u_j/m))² ≥ m²(m²-1)，以及未松弛的 J(P,Q,s) ≥ m²(m²-1)")
    for m in [2, 3, 4, 6]:
        best = 1e99; bestJ = 1e99
        for trial in range(200000 // m):
            u = np.exp(rng.normal(0, rng.choice([0.05, 0.5, 2.0]), m))
            val = np.sum(1 / u) * np.sum(np.sqrt(u.sum() - u / m)) ** 2
            best = min(best, val)
            if trial % 20 == 0:
                w = np.exp(rng.normal(0, rng.choice([0.05, 0.5, 2.0]), m))
                Vq, _ = np.linalg.qr(rng.standard_normal((m, m)) + 1j * rng.standard_normal((m, m)))
                s_ds = np.abs(Vq) ** 2
                if trial % 40 == 0:
                    s_ds = np.eye(m)[rng.permutation(m)]
                # J = (Σ1/u)(Σ1/w) Σ_ij u_i w_j (1 - s_ji/m)，其中 u = 1/P, w = 1/Q
                J = np.sum(1 / u) * np.sum(1 / w) * np.sum(np.outer(u, w) * (1 - s_ds.T / m))
                bestJ = min(bestJ, J)
        print(f"  m={m}: 随机 u 上左端最小值 {best:.6f}，J 的最小值 {bestJ:.6f}，m²(m²-1) = {m*m*(m*m-1)}")
    print(f"   [{time.time()-t0:.0f}s]")
