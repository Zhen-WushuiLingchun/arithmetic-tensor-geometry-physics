# -*- coding: utf-8 -*-
"""第 10 项第二阶段（Fable 亲自核）：
 S1 Codex 札记 relay-border.md 第 29-39 行的单参数构造：B f_j = t^{2l(j)-1} e_{j-r} (j>=r)，G e_i = t^{-2l(i)} f_i。
    用高精度算 I-W 的奇异值，核对 tau_R^2 -> max(L-R,0)（K<=R<=L），以及札记里显式 H 的秩与 |H+W-I|_F <= (sqrt D + sqrt K)/t。
 S2 relay-slope.md 的有限界：下界表达式等于构造的精确 p/eps；上界 D^2/C(b)^2 确实在自由优化值（子代理二）之上。"""
import math
import mpmath as mp
import numpy as np

def Lform(m, n):
    r = n - m
    if r == 0: return m * (m - 1) // 2
    s = m % r
    return (m * n + s * (r - s)) // 2

def codex_family(m, n, t):
    r = n - m
    l = lambda i: i // r
    B = mp.zeros(m, n); G = mp.zeros(n, m)
    for j in range(r, n):
        B[j - r, j] = t ** (2 * l(j) - 1)
    for i in range(m):
        G[i, i] = t ** (-2 * l(i))
    return B, G

def Wmat(B, G, m, n):
    D = m * n; W = mp.zeros(D, D)
    for a in range(m):
        for b in range(n):
            for c in range(m):
                for d in range(n):
                    W[a * n + b, c * n + d] = B[a, d] * G[b, c]
    return W

if __name__ == "__main__":
    mp.mp.dps = 60
    print("S1 Codex 的单参数构造")
    for (m, n) in [(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 6), (4, 7), (5, 7)]:
        D = m * n; L = Lform(m, n); K = D - L; r = n - m
        for t in (mp.mpf(100), mp.mpf(10 ** 4)):
            B, G = codex_family(m, n, t); W = Wmat(B, G, m, n)
            s = sorted(mp.svd_r(mp.eye(D) - W, compute_uv=False))
            small = sum(1 for x in s if x < mp.mpf('0.05')); ones = sum(1 for x in s if abs(x - 1) < mp.mpf('0.05')); big = sum(1 for x in s if x > 20)
            tauL = sum(x * x for x in s[:K])
            # 札记的显式 H：大箭头 (i,j)->(j-r,i)，l(j)>l(i)；在 (目标, 源) 上放 [[1,-a],[-1/a,1]]，未配对格放 1
            H = mp.zeros(D, D); used = set(); npairs = 0
            for i in range(m):
                for j in range(r, n):
                    if j // r > i // r:
                        a = t ** (2 * (j // r - i // r) - 1)
                        src = i * n + j; tgt = (j - r) * n + i
                        assert src not in used and tgt not in used
                        used.add(src); used.add(tgt); npairs += 1
                        H[tgt, tgt] = 1; H[tgt, src] = -a; H[src, tgt] = -1 / a; H[src, src] = 1
            for x in range(D):
                if x not in used: H[x, x] = 1
            sH = mp.svd_r(H, compute_uv=False)
            rankH = sum(1 for x in sH if x > mp.mpf(10) ** (-40))
            Ediff = H + W - mp.eye(D)
            err = mp.sqrt(sum(abs(x) ** 2 for x in Ediff)); bound = (mp.sqrt(D) + mp.sqrt(K)) / t
            line = f"  ({m},{n}) t={mp.nstr(t,3)}: L={L} K={K} 配对数={npairs}；I-W 奇异值: 小 {small} 个、近 1 的 {ones} 个、大 {big} 个；tau_L^2={mp.nstr(tauL,3)}；rank H={rankH}；|H+W-I|_F={mp.nstr(err,3)} ≤ {mp.nstr(bound,3)}: {err <= bound}"
            if t > 1000:
                gaps = []
                for R in range(max(K, 0), L + 1):
                    tau = sum(x * x for x in s[:D - R]); gaps.append(f"R={R}:{mp.nstr(tau,4)}")
                line += "；K≤R≤L 的 tau_R^2: " + ", ".join(gaps)
            print(line)

    print("S2 斜率札记的有限界")
    sub2 = {(2, 4): {1e-2: 1.3716500, 1e-3: 1.3369154, 1e-4: 1.3336900, 1e-5: 1.3333691},
            (2, 5): {1e-2: 2.1515047, 1e-3: 2.0896376, 1e-4: 2.0839616, 1e-5: 2.0833964},
            (3, 6): {1e-2: 1.1370419, 1e-3: 1.1261327, 1e-4: 1.1251140, 1e-5: 1.1250114},
            (3, 7): {1e-2: 1.5488409, 1e-3: 1.5328898, 1e-4: 1.5314145, 1e-5: 1.5312671}}
    for (m, n), tab in sub2.items():
        D = m * n; k = m * m - 1; g = m * math.sqrt(k); c = math.sqrt(1 - 1 / m)
        row = []
        for eps, val in tab.items():
            b = math.sqrt(D * eps); C = 2 * g * (1 - b * (1 + 1 / c)) - b * math.sqrt(D)
            v2 = D * eps / (k * (1 - eps)); v = math.sqrt(v2)
            lo = (D + k * v2) ** 2 / (k * (math.sqrt((D - 1) * v2 + m * m + k * v2 * v2) + math.sqrt(v2 + m * m)) ** 2)
            up = D * D / C ** 2 if C > 0 else float('inf')
            # 构造的精确 p/eps（直接算矩阵范数）
            t = 1 / v; S = np.zeros((m * m, m * m))
            for a in range(m):
                for bb in range(m):
                    S[a * m + bb, bb * m + a] = 1
            A0 = np.eye(m * m) - S / m
            Hn = math.sqrt(np.linalg.norm(A0) ** 2 + np.linalg.norm(A0 @ S) ** 2 / t ** 2 + t * t * m * m + m * m + m * (n - 2 * m))
            Wn = math.sqrt(1 + m * m * t * t); X2 = D + k / t ** 2
            direct = (X2 / (Hn + Wn) ** 2) / (k * v2 / (D + k * v2))
            row.append(f"ε={eps:.0e}: 下界 {lo:.6f}（直接算 {direct:.6f}） ≤ 自由优化 {val:.6f} ≤ 上界 {up:.4f}  [{lo <= val * (1 + 2e-6) and val <= up}]")
        print(f"  ({m},{n}) 极限 {n*n/(4*k):.6f}: " + "；".join(row))
