# -*- coding: utf-8 -*-
"""中继逼近题（第 10 项）第一阶段：数值工具与小规模实验。

W(u⊗v) = Bv⊗Gu，即 W[(a,b),(c,d)] = B[a,d] G[b,c]，B: m×n，G: n×m。
tau2(B, G, R) = I - W 去掉最大的 R 个奇异值后剩余奇异值的平方和 = dist_F(I - W, 秩≤R)²。
对任何 R：sup F = 1 - inf_W tau2 / D（W 的集合是锥，尺度已含在内）。

用法：python relay_border_opt.py [thr|gap|slope]
"""
import sys, math, time
import numpy as np
from scipy.optimize import minimize

def build_W(B, G):
    m, n = B.shape
    return np.einsum('ad,bc->abcd', B, G).reshape(m * n, m * n)

def tau2_grad(x, m, n, R, cplx=False):
    D = m * n
    if cplx:
        z = x[:2 * D] + 1j * x[2 * D:]
    else:
        z = x
    B = z[:D].reshape(m, n); G = z[D:].reshape(n, m)
    N = np.eye(D) - build_W(B, G)
    U, s, Vh = np.linalg.svd(N)
    f = float(np.sum(s[R:] ** 2))
    Nt = (U[:, R:] * s[R:]) @ Vh[R:, :]                 # N 减去最佳秩 R 逼近
    T = Nt.reshape(m, n, m, n)
    gB = -2 * np.einsum('abcd,bc->ad', T, np.conj(G))
    gG = -2 * np.einsum('abcd,ad->bc', T, np.conj(B))
    gz = np.concatenate([gB.ravel(), gG.ravel()])
    if cplx:
        return f, np.concatenate([gz.real, gz.imag])
    return f, gz.real

def inf_tau2(m, n, R, starts=20, maxiter=3000, seed=0, cplx=False, x0s=None):
    rng = np.random.default_rng(seed)
    D = m * n; best = (np.inf, None)
    npar = 2 * D * (2 if cplx else 1)
    inits = list(x0s) if x0s else []
    for k in range(starts):
        sc = [0.3, 1.0, 3.0][k % 3]
        inits.append(sc * rng.normal(size=npar) / math.sqrt(max(m, n)))
    vals = []
    for x0 in inits:
        res = minimize(tau2_grad, x0, args=(m, n, R, cplx), jac=True, method='L-BFGS-B', options=dict(maxiter=maxiter, maxfun=4 * maxiter, ftol=1e-15, gtol=1e-12))
        vals.append(res.fun)
        if res.fun < best[0]:
            best = (res.fun, res.x)
    x = best[1]; z = x[:2 * D] + 1j * x[2 * D:] if cplx else x
    B = z[:D].reshape(m, n); G = z[D:].reshape(n, m)
    return best[0], np.linalg.norm(B) * np.linalg.norm(G), sorted(vals), (B, G)

def T(s):
    return s * (s + 1) // 2

def Kconj(m, n):
    z = min(m, n - m)
    return T(m) + z * (z - 1) // 2

def family(m, n, t):
    """第一阶段的构造：B = [I | 0]，G = [I; tZ]，Z 把前 ζ 个基向量送到后面的坐标。"""
    z = min(m, n - m)
    B = np.zeros((m, n)); B[:, :m] = np.eye(m)
    G = np.zeros((n, m)); G[:m, :] = np.eye(m)
    for i in range(z):
        G[m + i, i] = t
    return B, G

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "thr"
    t0 = time.time()
    if mode == "thr":
        print("一、门槛：K = D - R 个奇异值能否同时趋零。K_conj = T(m) + C(ζ,2)，ζ = min(m, n-m)")
        print("  (m,n)  D  K_conj | K = K_conj：构造族 t=30 的 tau2 | K = K_conj+1：随机起点的 inf tau2（最小的三个值）、对应的 |W|")
        for (m, n) in [(2, 2), (2, 3), (3, 3), (2, 4), (3, 4), (2, 5), (3, 5), (4, 4), (3, 6), (4, 5), (4, 6)]:
            D = m * n; K = Kconj(m, n)
            B, G = family(m, n, 30.0)
            f0, _ = tau2_grad(np.concatenate([B.ravel(), G.ravel()]), m, n, D - K)
            if K + 1 <= D:
                st = 24 if D <= 12 else 12
                f1, nw, vals, _ = inf_tau2(m, n, D - K - 1, starts=st, maxiter=2500, seed=m * 10 + n)
                extra = f"{f1:.5f}（{vals[0]:.4f}, {vals[1]:.4f}, {vals[2]:.4f}），|W| = {nw:.1f}"
            else:
                extra = "—"
            print(f"  ({m},{n})  {D:2d}  {K:2d} | {f0:.2e} | {extra}   [{time.time() - t0:.0f}s]", flush=True)
    elif mode == "gap":
        print("二、门槛以下：inf tau2（= D(1 - sup F)）随 R 的变化；括号里是取到该值时的 |W|")
        for (m, n) in [(2, 3), (3, 3), (2, 4), (3, 4), (2, 5), (3, 5), (4, 4)]:
            D = m * n; K = Kconj(m, n); row = []
            for R in range(0, D - K + 1):
                st = 18 if D <= 12 else 9
                f1, nw, vals, _ = inf_tau2(m, n, R, starts=st, maxiter=2500, seed=100 + R)
                row.append(f"R={R}: {f1:.4f} ({nw:.0f})")
            print(f"  ({m},{n}) D={D}, R_b猜测={D - K}, R_exact={D - T(m)}： " + "； ".join(row) + f"   [{time.time() - t0:.0f}s]", flush=True)
