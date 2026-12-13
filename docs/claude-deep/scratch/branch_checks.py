# -*- coding: utf-8 -*-
"""分支对照（branch-map）用到的小核查。

(A) 方格图的圈空间 C = Z_1(G; F_2)（环面码的圈气基态）：
    割秩公式 log2 r(A) = |V_A ∩ V_B| + 1 - c_A - c_B 的暴力核对；
    Gaussian 割积分与 "Σ_v W(star v) - W(S)" 的比较。
(B) 四点弦振幅的低能展开：Veneziano 与 Virasoro–Shapiro 的指数公式。
(C) Lee–Yang 极小模型的结构常数与 Gamma 值；乘法关系的 PSLQ 试探。
(D) Hoffman 维数 d_w 与权 8 的计数。
"""
import itertools
import math
import random
import mpmath as mp

random.seed(20261214)

# ---------------------------------------------------------------- (A)
def grid(L):
    """L x L 个顶点的方格图。返回顶点数、边表 [(u, v)]、边中点坐标。"""
    vid = lambda i, j: i * L + j
    edges, mids = [], []
    for i in range(L):
        for j in range(L - 1):
            edges.append((vid(i, j), vid(i, j + 1))); mids.append((i, j + 0.5))
    for i in range(L - 1):
        for j in range(L):
            edges.append((vid(i, j), vid(i + 1, j))); mids.append((i + 0.5, j))
    return L * L, edges, mids

def f2_rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p == 0:
            continue
        r += 1
        low = p & -p
        rows = [x ^ p if x & low else x for x in rows]
    return r

def cycle_basis(nv, edges):
    """圈空间的一组基（位掩码），用生成树的基本圈。"""
    parent = {0: None}; depth = {0: 0}; tree_edge = {}
    adj = {}
    for k, (u, v) in enumerate(edges):
        adj.setdefault(u, []).append((v, k)); adj.setdefault(v, []).append((u, k))
    stack = [0]; used = set()
    while stack:
        u = stack.pop()
        for v, k in adj[u]:
            if v not in parent:
                parent[v] = u; depth[v] = depth[u] + 1; tree_edge[v] = k; used.add(k); stack.append(v)
    basis = []
    for k, (u, v) in enumerate(edges):
        if k in used:
            continue
        mask = 1 << k
        a, b = u, v
        while a != b:
            if depth[a] < depth[b]:
                a, b = b, a
            mask ^= 1 << tree_edge[a]; a = parent[a]
        basis.append(mask)
    return basis

def components(vertex_set, edge_list):
    par = {v: v for v in vertex_set}
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for u, v in edge_list:
        par[find(u)] = find(v)
    return len({find(v) for v in vertex_set})

def cut_data(nv, edges, basis, A):
    """A 是边下标集合。返回 (暴力 log2 r, 公式值, c_A, c_B, 界面顶点数)。"""
    ne = len(edges)
    maskA = sum(1 << k for k in A); maskB = ((1 << ne) - 1) ^ maskA
    brute = f2_rank(b & maskA for b in basis) + f2_rank(b & maskB for b in basis) - len(basis)
    EA = [edges[k] for k in A]; EB = [edges[k] for k in range(ne) if k not in A]
    VA = {x for e in EA for x in e}; VB = {x for e in EB for x in e}
    if not EA or not EB:
        return brute, 0, 1, 1, 0
    cA, cB = components(VA, EA), components(VB, EB)
    return brute, len(VA & VB) + 1 - cA - cB, cA, cB, len(VA & VB)

print("(A) 方格图圈空间的割秩")
for L in (3, 4, 5, 6):
    nv, edges, mids = grid(L)
    basis = cycle_basis(nv, edges)
    assert len(basis) == len(edges) - nv + 1 == (L - 1) ** 2
    # 随机子集（任意割）上核对公式
    bad = 0
    for _ in range(300):
        A = {k for k in range(len(edges)) if random.random() < 0.5}
        b, f, *_ = cut_data(nv, edges, basis, A)
        bad += (b != f)
    # 半平面割：Gaussian 割积分
    ntrial = 4000
    tot_int = tot_star = tot_width = 0.0
    nonconn = ncuts = 0
    star = {}
    for k, (u, v) in enumerate(edges):
        star.setdefault(u, []).append(k); star.setdefault(v, []).append(k)
    for _ in range(ntrial):
        g = (random.gauss(0, 1), random.gauss(0, 1))
        proj = [g[0] * m[0] + g[1] * m[1] for m in mids]
        order = sorted(range(len(edges)), key=lambda k: proj[k])
        integral = 0.0
        for i in range(1, len(order)):
            gap = proj[order[i]] - proj[order[i - 1]]
            if gap <= 0:
                continue
            A = set(order[i:])
            b, f, cA, cB, _ = cut_data(nv, edges, basis, A)
            assert b == f
            ncuts += 1; nonconn += (cA + cB > 2)
            integral += gap * b
        tot_int += integral
        tot_star += sum(max(proj[k] for k in ks) - min(proj[k] for k in ks) for ks in star.values())
        tot_width += max(proj) - min(proj)
    c = math.sqrt(2 * math.pi) / 2
    H = c * tot_int / ntrial; S = c * tot_star / ntrial; W = c * tot_width / ntrial
    print(f"  L={L}: dim C={len(basis)}, 随机割上公式不符 {bad}/300; "
          f"半平面割中两侧不全连通的比例 {nonconn/ncuts:.3f}")
    print(f"        割积分 H = {H:.4f} bit;  Σ_v W(star v) = {S:.4f};  W(S) = {W:.4f};  "
          f"Σ_v W(star v) - W(S) = {S - W:.4f};  差 = {H - (S - W):+.4f}")

# ---------------------------------------------------------------- (B)
mp.mp.dps = 30
print("\n(B) 四点振幅的指数公式")
s, t = mp.mpf("0.13"), mp.mpf("0.21")
lhs = mp.gamma(1 - s) * mp.gamma(1 - t) / mp.gamma(1 - s - t)
rhs = mp.exp(sum(mp.zeta(n) / n * (s ** n + t ** n - (s + t) ** n) for n in range(2, 200)))
print("  Veneziano:  Γ(1-s)Γ(1-t)/Γ(1-s-t) =", mp.nstr(lhs, 20), "  指数公式 =", mp.nstr(rhs, 20))
print("  前几项: 1 - ζ(2) s t - ζ(3) s t (s+t) =", mp.nstr(1 - mp.zeta(2) * s * t - mp.zeta(3) * s * t * (s + t), 12))
u = -s - t
lhs = (mp.gamma(1 - s) * mp.gamma(1 - t) * mp.gamma(1 - u)) / (mp.gamma(1 + s) * mp.gamma(1 + t) * mp.gamma(1 + u))
rhs = mp.exp(2 * sum(mp.zeta(2 * k + 1) / (2 * k + 1) * (s ** (2 * k + 1) + t ** (2 * k + 1) + u ** (2 * k + 1)) for k in range(1, 100)))
print("  Virasoro–Shapiro:  ΠΓ(1-x)/ΠΓ(1+x) =", mp.nstr(lhs, 20), "  指数公式 =", mp.nstr(rhs, 20))
stu = s * t * u
print("  前几项: 1 + 2ζ(3) stu + ζ(5) stu (s²+t²+u²) + 2ζ(3)² (stu)² =",
      mp.nstr(1 + 2 * mp.zeta(3) * stu + mp.zeta(5) * stu * (s * s + t * t + u * u) + 2 * mp.zeta(3) ** 2 * stu ** 2, 14))

# ---------------------------------------------------------------- (C)
mp.mp.dps = 60
print("\n(C) Lee–Yang 结构常数与 Gamma 值")
G = mp.gamma
C2 = G(mp.mpf(6) / 5) ** 2 * G(mp.mpf(1) / 5) * G(mp.mpf(2) / 5) / (G(mp.mpf(3) / 5) * G(mp.mpf(4) / 5) ** 3)
print("  |C|^2 = Γ(6/5)²Γ(1/5)Γ(2/5)/(Γ(3/5)Γ(4/5)³) =", mp.nstr(C2, 15), "  |C| =", mp.nstr(mp.sqrt(C2), 10))
alt = G(mp.mpf(1) / 5) ** 6 * G(mp.mpf(2) / 5) ** 2 * mp.sin(mp.pi / 5) ** 3 * mp.sin(2 * mp.pi / 5) / (25 * mp.pi ** 4)
print("  用反射公式改写: Γ(1/5)^6 Γ(2/5)^2 sin³(π/5) sin(2π/5) / (25 π^4) =", mp.nstr(alt, 15))
dup = G(mp.mpf(1) / 5) * G(mp.mpf(7) / 10) - 2 ** (mp.mpf(3) / 5) * mp.sqrt(mp.pi) * G(mp.mpf(2) / 5)
print("  倍元公式 Γ(1/5)Γ(7/10) - 2^(3/5) √π Γ(2/5) =", mp.nstr(dup, 5))
logs = [mp.log(mp.pi), mp.log(G(mp.mpf(1) / 5)), mp.log(G(mp.mpf(2) / 5)), mp.log(2), mp.log(5),
        mp.log((1 + mp.sqrt(5)) / 2)]
rel = mp.pslq(logs, maxcoeff=2000, maxsteps=200000)
print("  log π, log Γ(1/5), log Γ(2/5), log 2, log 5, log φ 的整数关系 (|系数| ≤ 2000):", rel)

# ---------------------------------------------------------------- (D)
print("\n(D) Hoffman 维数")
d = [1, 0, 1]
for w in range(3, 13):
    d.append(d[w - 2] + d[w - 3])
print("  d_0..d_12 =", d)
count = lambda w: sum(1 for n in range(w // 2 + 1) for word in itertools.product((2, 3), repeat=n) if sum(word) == w)
assert all(count(w) == d[w] for w in range(13))
# 权 8：π² 与奇 zeta 的单项式个数
mono = [(a, b, c, e) for a in range(5) for b in range(3) for c in range(2) for e in range(2)
        if 2 * a + 3 * b + 5 * c + 7 * e == 8]
print("  权 8 中 ζ(2)^a ζ(3)^b ζ(5)^c ζ(7)^e 的单项式:", mono, " 共", len(mono), "个;  d_8 =", d[8])
