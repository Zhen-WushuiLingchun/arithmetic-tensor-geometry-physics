# -*- coding: utf-8 -*-
"""主块不等式 (★) 的松弛检验。

记 (x, y) 是 W = Z^T 的一对奇异向量，σ 是奇异值，η = y^T x >= 0，h = η^2。
u = C conj(y)，v = D conj(x)，p⊥ = C x⊥，r⊥ = D y⊥（x⊥ ⊥ conj(y)，y⊥ ⊥ conj(x)）。
已知关系：<u,v> = σ，<p⊥,v> = 0，<u,r⊥> = 0，|u|^2+|p⊥|^2 <= 1，|v|^2+|r⊥|^2 <= 1。
p = η u + η' p⊥，r = η v + η' r⊥。

(★)  Ψ = 2 + 2 Re<p,r> - 2σ^2 - σ(|p|^2+|r|^2) >= 0 ？

这里只用上面列出的关系（松弛问题），在 C^n 里对四个向量做对抗搜索。
若松弛问题的最小值为负，说明证明 (★) 还要用别的关系。
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7)
n = 4

def psi(params):
    h = 1 / (1 + np.exp(-params[0]))
    vecs = (params[1:1 + 8 * n].reshape(4, 2, n))
    u, v, pr, rr = (vecs[i, 0] + 1j * vecs[i, 1] for i in range(4))
    # 相位：让 <u,v> 为非负实数
    ip = np.vdot(u, v)
    if abs(ip) > 0:
        v = v * np.conj(ip) / abs(ip)
    # p⊥ ⊥ v，r⊥ ⊥ u
    pp = pr - v * np.vdot(v, pr) / np.vdot(v, v).real
    rp = rr - u * np.vdot(u, rr) / np.vdot(u, u).real
    # 归一化：|u|^2+|p⊥|^2 <= 1，|v|^2+|r⊥|^2 <= 1（用两个缩放参数压到 <= 1）
    s1 = 1 / (1 + np.exp(-params[-2])); s2 = 1 / (1 + np.exp(-params[-1]))
    n1 = np.sqrt(np.vdot(u, u).real + np.vdot(pp, pp).real); n2 = np.sqrt(np.vdot(v, v).real + np.vdot(rp, rp).real)
    u, pp = u * np.sqrt(s1) / n1, pp * np.sqrt(s1) / n1
    v, rp = v * np.sqrt(s2) / n2, rp * np.sqrt(s2) / n2
    sigma = np.vdot(u, v).real
    eta, etap = np.sqrt(h), np.sqrt(1 - h)
    p = eta * u + etap * pp; r = eta * v + etap * rp
    val = 2 + 2 * np.vdot(p, r).real - 2 * sigma ** 2 - sigma * (np.vdot(p, p).real + np.vdot(r, r).real)
    return val, (h, sigma, np.vdot(u, u).real, np.vdot(v, v).real, np.vdot(pp, pp).real, np.vdot(rp, rp).real,
                 np.vdot(u, pp), np.vdot(v, rp), np.vdot(pp, rp))

best = (np.inf, None)
for trial in range(300):
    x0 = rng.standard_normal(1 + 8 * n + 2)
    res = minimize(lambda z: psi(z)[0], x0, method='BFGS', options={'maxiter': 400, 'gtol': 1e-9})
    if res.fun < best[0]:
        best = (res.fun, psi(res.x)[1])
print("松弛问题里 Ψ 的最小值（300 个起点）:", f"{best[0]:+.6e}")
h, sigma, a, b, pi_, rho, g1, g2, g3 = best[1]
print(f"  取到处: h={h:.4f}, σ={sigma:.4f}, |u|^2={a:.4f}, |v|^2={b:.4f}, |p⊥|^2={pi_:.4f}, |r⊥|^2={rho:.4f}")
print(f"          <u,p⊥>={g1:.4f}, <v,r⊥>={g2:.4f}, <p⊥,r⊥>={g3:.4f}")
