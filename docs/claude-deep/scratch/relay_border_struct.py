# -*- coding: utf-8 -*-
"""第 10 项第一阶段（Fable 亲自核）：看 (m,n,R) 的最优解结构。"""
import sys, numpy as np
from relay_border_opt import build_W, inf_tau2
np.set_printoptions(precision=3, suppress=True, linewidth=200)
m, n, R = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
st = int(sys.argv[4]) if len(sys.argv) > 4 else 12
D = m * n
f, nw, vals, (B, G) = inf_tau2(m, n, R, starts=st, maxiter=6000, seed=5)
print(f"({m},{n}) R={R} K={D-R}: inf tau2 = {f:.5f}, |B||G| = {nw:.1f}; 各起点: {np.round(vals[:8],4)}")
W = build_W(B, G)
s = np.linalg.svd(np.eye(D) - W, compute_uv=False)[::-1]
print("  I-W 的奇异值(升序):", np.round(s, 4))
print("  B 的奇异值:", np.round(np.linalg.svd(B, compute_uv=False), 4), " G 的奇异值:", np.round(np.linalg.svd(G, compute_uv=False), 4))
sc = np.sqrt(np.linalg.norm(G) / np.linalg.norm(B)); Bn, Gn = B * sc, G / sc
print("  平衡后 B G 的本征值:", np.round(np.linalg.eigvals(Bn @ Gn), 4))
print("  W 的本征值(模最大的 8 个):", np.round(sorted(np.linalg.eigvals(W), key=lambda z: -abs(z))[:8], 3))
