# -*- coding: utf-8 -*-
"""第 10 项第一阶段（Fable 亲自核）：递推构造的小奇异值个数，用 mpmath 高精度。
   n ≥ 2m：B = [I|0]，G = [I; S I; 0]。  m<n<2m：b = [δE; B']，G1 = [0|G']，B = [b|0]，G = [G1; t[I_ζ|0]]，
   其中 (B',G') 是 (m-ζ, m) 的构造，E 的行张成 B' 行空间的正交补；δ = 1/(P S)，t = P² S²，P = |B'||G'|。"""
import sys, time
import mpmath as mp

def fro(M):
    return mp.sqrt(sum(abs(x) ** 2 for x in M))

def construct(m, n, S):
    z = n - m
    if n >= 2 * m:
        B = mp.zeros(m, n); G = mp.zeros(n, m)
        for i in range(m):
            B[i, i] = 1; G[i, i] = 1; G[m + i, i] = S
        return B, G
    if z == 0:
        return mp.eye(m), mp.eye(m)
    Bs, Gs = construct(m - z, m, S)                 # (m-z)×m, m×(m-z)
    P = fro(Bs) * fro(Gs); delta = 1 / (P * S); t = P * P * S * S
    # E：Bs 行空间的正交补。递推构造里 Bs = [b'|0]，b' 可逆，故取 E = [0 | I_z]
    B = mp.zeros(m, n); G = mp.zeros(n, m)
    for i in range(z):
        B[i, (m - z) + i] = delta
    for i in range(m - z):
        for j in range(m):
            B[z + i, j] = Bs[i, j]
    # 校验 E ⟂ Bs 的行
    assert all(Bs[i, (m - z) + k] == 0 for i in range(m - z) for k in range(z))
    for i in range(m):
        for j in range(m - z):
            G[i, z + j] = Gs[i, j]
    for i in range(z):
        G[m + i, i] = t
    return B, G

def count(m, n, S, dps):
    mp.mp.dps = dps
    B, G = construct(m, n, mp.mpf(S))
    D = m * n
    A = mp.eye(D)
    for a in range(m):
        for b in range(n):
            for c in range(m):
                for d in range(n):
                    A[a * n + b, c * n + d] -= B[a, d] * G[b, c]
    s = sorted(mp.svd_r(A, compute_uv=False))
    small = [x for x in s if x < mp.mpf('1e-2')]
    nxt = s[len(small)] if len(small) < D else None
    ones = sum(1 for x in s if abs(x - 1) < mp.mpf('1e-6'))
    return len(small), (max(small) if small else None), nxt, ones, fro(B) * fro(G)

if __name__ == "__main__":
    cases = [(2, 3, 60), (3, 5, 60), (4, 6, 80), (3, 4, 120), (5, 7, 160)]
    for (m, n, dps) in cases:
        t0 = time.time()
        for S in (1e3, 1e5):
            k, mx, nxt, ones, nw = count(m, n, S, dps)
            print(f"({m},{n}) S={S:.0e}: 小奇异值 {k} 个（其中最大 {mp.nstr(mx, 3)}），下一个 {mp.nstr(nxt, 4)}，恰为 1 的有 {ones} 个，|B||G| = {mp.nstr(nw, 3)}   [{time.time()-t0:.0f}s]", flush=True)
