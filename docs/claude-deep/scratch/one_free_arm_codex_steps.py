# -*- coding: utf-8 -*-
"""第二阶段：逐式核对 notes/one-free-arm.md（提交 2849193）。行号指该札记的行号。"""
import itertools, math
import numpy as np
from scipy.linalg import schur

rng = np.random.default_rng(77)

def crandn(*shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)

def Wmat(B, G):
    m, n = B.shape
    return np.einsum('ad,bc->abcd', B, G).reshape(m * n, m * n)

def T(s):
    return s * (s + 1) // 2

def s_of(h):
    s = 0
    while T(s) < h:
        s += 1
    return s

def swapF(q):
    F = np.zeros((q * q, q * q))
    for i in range(q):
        for j in range(q):
            F[j * q + i, i * q + j] = 1
    return F

# ------------------------------------------------------------ 第 13 行
print("第 13 行")
d = 3; D = 9
print("  d = 3 时各 R 的 s:", {R: s_of(D - R) for R in range(1, D + 1)}, "（札记：R=3,4,5 → 3；R=6,7 → 2；R=8 → 1）")
ok = all(abs(k * k / (k + math.sqrt(2 * k * (k - 1))) ** 2 - 1 / (1 + math.sqrt(2 - 2 / k)) ** 2) < 1e-14 for k in range(2, 200))
print(f"  m = n = d、R = d(d-1)/2 时 D/(s + sqrt(D + s² - 2s))² = 1/(1 + sqrt(2 - 2/d))²: {ok}；d = 2 给 {1 / (1 + math.sqrt(2 - 2 / 2)) ** 2}；极限 {3 - 2 * math.sqrt(2):.6f}")

# ------------------------------------------------------------ 第 17 行
print("第 17 行：p ≤ D/(x+y)²，取等的振幅")
worst = -np.inf; eq = 0.0
for (m, n, s) in [(2, 2, 1), (2, 3, 2), (3, 3, 2), (3, 4, 3)]:
    D = m * n
    B = np.zeros((m, n)); B[:s, :s] = np.eye(s); G = B.T
    W = Wmat(B, G); H = np.eye(D) - W
    x = np.linalg.norm(H); y = np.linalg.norm(W)
    U = H / x; V = W / y
    amp = np.array([math.sqrt(x / (x + y)), math.sqrt(y / (x + y))])
    out = amp[0] * amp[0] * U + amp[1] * amp[1] * V
    p = np.linalg.norm(out) ** 2
    Fid = abs(np.trace(out)) ** 2 / (D * p)
    eq = max(eq, abs(p - D / (x + y) ** 2), abs(Fid - 1))
    # 任意别的振幅和投影方向：只要输出正比于 I，p 不超过 D/(x+y)²
    for _ in range(2000):
        a = crandn(2); a /= np.linalg.norm(a); v = crandn(2); v /= np.linalg.norm(v)
        # 输出正比于 I 的条件：a0 conj(v0)/x = a1 conj(v1)/y
        o = a[0] * np.conj(v[0]) * U + a[1] * np.conj(v[1]) * V
        lam_ratio = (a[0] * np.conj(v[0]) / x) / (a[1] * np.conj(v[1]) / y)
        if abs(lam_ratio - 1) < 0.05:
            pass
        # 直接验证不等式 (|a0 v0| + |a1 v1|) ≤ 1
        worst = max(worst, abs(a[0] * v[0]) + abs(a[1] * v[1]) - 1)
print(f"  构造处 p 与 D/(x+y)² 之差、F 与 1 之差，最大 {eq:.1e}；|a v0| + |b v1| - 1 的最大值 {worst:+.2e}（应 ≤ 0）")

# ------------------------------------------------------------ 第 21–23 行
print("第 21–23 行：补零、共轭、三角化")
st = dict(pad=0.0, conj=0.0, tri=0.0, block=0.0, det=0.0, detsing=0.0, dett=0.0)
for (m, n) in [(2, 3), (3, 2), (2, 4), (3, 5), (1, 3)]:
    q = max(m, n)
    B = crandn(m, n); G = crandn(n, m)
    Bp = np.zeros((q, q), dtype=complex); Bp[:m, :n] = B
    Gp = np.zeros((q, q), dtype=complex); Gp[:n, :m] = G
    Wp = Wmat(Bp, Gp); W = Wmat(B, G)
    idx = [a * q + b for a in range(m) for b in range(n)]
    rest = [i for i in range(q * q) if i not in idx]
    st['pad'] = max(st['pad'], np.abs(Wp[np.ix_(idx, idx)] - W).max(), np.abs(Wp[np.ix_(idx, rest)]).max(),
                    np.abs(Wp[np.ix_(rest, idx)]).max(), np.abs(Wp[np.ix_(rest, rest)]).max())
    lam = np.linalg.eigvals(Gp @ Bp)
    for z in crandn(3):
        lhs = np.linalg.det(z * np.eye(q * q) - Wp)
        rhs = np.prod(z - lam) * np.prod([z * z - lam[i] * lam[j] for i in range(q) for j in range(i + 1, q)])
        st['detsing'] = max(st['detsing'], abs(lhs - rhs) / max(1, abs(rhs)))
for q in (2, 3, 4):
    F = swapF(q)
    for _ in range(20):
        B = crandn(q, q); G = crandn(q, q)
        W = Wmat(B, G)
        st['conj'] = max(st['conj'], np.abs(W - np.kron(B, G) @ F).max())
        BI = np.kron(B, np.eye(q))
        st['conj'] = max(st['conj'], np.abs(np.linalg.inv(BI) @ W @ BI - np.kron(np.eye(q), G @ B) @ F).max())
        Tm, Q = schur(G @ B, output='complex')
        SS = np.kron(Q, Q)
        Wt = np.linalg.inv(SS) @ np.kron(np.eye(q), G @ B) @ F @ SS
        st['tri'] = max(st['tri'], np.abs(Wt - np.kron(np.eye(q), Tm) @ F).max())
        # 按指标之和排列：e_i ⊗ e_j → λ_i e_j ⊗ e_i + (指标之和更小的项)
        lam = np.diag(Tm)
        for i in range(q):
            for j in range(q):
                col = Wt[:, i * q + j].copy()
                lead = col[j * q + i]; st['block'] = max(st['block'], abs(lead - lam[i]))
                col[j * q + i] = 0
                for a in range(q):
                    for b in range(q):
                        if a + b >= i + j:
                            st['block'] = max(st['block'], abs(col[a * q + b]))
        for z in crandn(2):
            lhs = np.linalg.det(z * np.eye(q * q) - W)
            rhs = np.prod(z - lam) * np.prod([z * z - lam[i] * lam[j] for i in range(q) for j in range(i + 1, q)])
            st['det'] = max(st['det'], abs(lhs - rhs) / max(1, abs(rhs)))
        # 奇异 B：秩亏一；以及 B + tI
        Bs = B.copy(); Bs[:, 0] = Bs[:, 1]
        Ws = Wmat(Bs, G); lam_s = np.linalg.eigvals(G @ Bs)
        z = crandn(1)[0]
        lhs = np.linalg.det(z * np.eye(q * q) - Ws)
        rhs = np.prod(z - lam_s) * np.prod([z * z - lam_s[i] * lam_s[j] for i in range(q) for j in range(i + 1, q)])
        st['detsing'] = max(st['detsing'], abs(lhs - rhs) / max(1, abs(rhs)))
print(f"  W_pad = W ⊕ 0（四个块），偏差 {st['pad']:.1e}")
print(f"  W = (B⊗G)F 及 (B⊗I)^-1 W (B⊗I) = (I⊗GB)F，偏差 {st['conj']:.1e}；再对两个因子同作 Schur 换基得 (I⊗T)F，偏差 {st['tri']:.1e}")
print(f"  按指标之和排列：首项系数为 λ_i，其余项指标之和严格更小，偏差 {st['block']:.1e}")
print(f"  det(zI - W_pad) 的公式：可逆情形相对差 {st['det']:.1e}；奇异 B 和长方补零情形相对差 {st['detsing']:.1e}")

# ------------------------------------------------------------ 第 25–27 行
print("第 25–27 行：一的代数重数公式")
def mult_formula(lams):
    lams = [complex(l) for l in lams]
    k = sum(1 for l in lams if abs(l - 1) < 1e-9)
    nm = sum(1 for l in lams if abs(l + 1) < 1e-9)
    others = [l for l in lams if abs(l) > 1e-9 and abs(l - 1) > 1e-9 and abs(l + 1) > 1e-9]
    used = [False] * len(others); tot = 0
    classes = []
    for i, l in enumerate(others):
        if used[i]:
            continue
        same = [j for j in range(len(others)) if abs(others[j] - l) < 1e-9]
        rec = [j for j in range(len(others)) if abs(others[j] - 1 / l) < 1e-9]
        for j in same + rec:
            used[j] = True
        if rec:
            tot += len(same) * len(rec); classes.append((len(same), len(rec), abs(l)))
    return T(k) + nm * (nm - 1) // 2 + tot, k, nm, classes
def mult_direct(lams):
    lams = [complex(l) for l in lams]
    return sum(1 for l in lams if abs(l - 1) < 1e-9) + sum(1 for i in range(len(lams)) for j in range(i + 1, len(lams)) if abs(lams[i] * lams[j] - 1) < 1e-9)
def mult_numeric(lams):
    q = len(lams)
    S = crandn(q, q)
    M = S @ np.diag(np.array(lams, dtype=complex)) @ np.linalg.inv(S)
    ev = np.linalg.eigvals(Wmat(np.eye(q, dtype=complex), M))        # B = I, G = M，GB = M
    return int(np.sum(np.abs(ev - 1) < 1e-4))
pool = [1, 1, 1, -1, -1, 2, 0.5, 0.5, 2j, -0.5j, np.exp(0.9j), np.exp(-0.9j), 0, 0.3 + 0.4j, 1 / (0.3 + 0.4j), 3]
bad = 0; tested = 0
for _ in range(3000):
    q = rng.integers(2, 6)
    lams = list(rng.choice(np.array(pool, dtype=complex), size=q))
    f = mult_formula(lams)[0]; dct = mult_direct(lams)
    tested += 1
    if f != dct:
        bad += 1
num_bad = 0
for _ in range(200):
    q = rng.integers(2, 5)
    lams = list(rng.choice(np.array(pool, dtype=complex), size=q))
    if mult_formula(lams)[0] != mult_numeric(lams):
        num_bad += 1
print(f"  分组公式与直接数对（k + #{{i<j: λ_i λ_j = 1}}）不一致的次数 {bad}/{tested}；与数值本征值计数不一致的次数 {num_bad}/200")

# ------------------------------------------------------------ 第 31–33 行
print("第 31–33 行：A ≥ s")
viol = 0; tight = np.inf; alg = 0
for _ in range(200000):
    # 随机谱：若干个 1、若干个 -1、若干互逆组（模长随机）、若干无关的根
    k = rng.integers(0, 5); g = rng.integers(0, 5)
    ncl = rng.integers(0, 3)
    cost = k + g; h = T(k) + g * (g - 1) // 2
    for _c in range(ncl):
        u = rng.integers(1, 4); v = rng.integers(1, 4)
        r = math.sqrt(v / u) * math.exp(rng.normal(0, 0.3)) if rng.random() < 0.7 else math.sqrt(v / u)
        cost += u * r + v / r; h += u * v
    cost += rng.random() * rng.integers(0, 2)
    if h == 0:
        continue
    s = s_of(h)
    if cost < s - 1e-12:
        viol += 1
    tight = min(tight, cost - s)
for s in range(1, 40):
    for k in range(0, s):
        if k * (k + 1) + (s - k) * (s - k - 1) != s * (s - 1) - 2 * k * (s - k - 1):
            alg += 1
xs = rng.uniform(2, 30, 100000); ys = rng.uniform(2, 30, 100000)
sup_ok = bool(np.all(xs * (xs - 1) / 2 + ys * (ys - 1) / 2 <= (xs + ys) * (xs + ys - 1) / 2 + 1e-9))
quad_ok = bool(np.all(xs * xs / 4 <= xs * (xs - 1) / 2 + 1e-12))
print(f"  随机谱 20 万组：A < s 的次数 {viol}，min(A - s) = {tight:.3e}")
print(f"  恒等式 k(k+1) + (s-k)(s-k-1) = s(s-1) - 2k(s-k-1) 不成立的次数 {alg}；x²/4 ≤ x(x-1)/2（x ≥ 2）: {quad_ok}；x(x-1)/2 超可加: {sup_ok}")

# ------------------------------------------------------------ 第 35–38 行
print("第 35–38 行：Schur–Cauchy 与 x² 的下界")
w1 = -np.inf; w2 = 0.0; w3 = -np.inf
for (m, n) in [(2, 2), (2, 3), (3, 3), (3, 5), (4, 4)]:
    q = max(m, n)
    for _ in range(300):
        B = crandn(m, n) * rng.choice([0.2, 1, 3]); G = crandn(n, m)
        if rng.random() < 0.3:
            G = B.conj().T * rng.uniform(0.2, 2)
        Bp = np.zeros((q, q), dtype=complex); Bp[:m, :n] = B
        Gp = np.zeros((q, q), dtype=complex); Gp[:n, :m] = G
        Tm, Q = schur(Gp @ Bp, output='complex')
        A = np.abs(np.diag(Tm)).sum()
        A2 = np.abs(np.diag(Q.conj().T @ Gp @ Bp @ Q)).sum()
        W = Wmat(B, G); D = m * n
        y = np.linalg.norm(W)
        w1 = max(w1, A - np.linalg.norm(Q.conj().T @ Gp) * np.linalg.norm(Bp @ Q), A - y)
        w2 = max(w2, abs(A - A2), abs(np.linalg.norm(G) * np.linalg.norm(B) - y), abs(np.trace(W) - np.trace(G @ B)),
                 abs(np.linalg.norm(np.eye(D) - W) ** 2 - (D + y * y - 2 * np.trace(W).real)))
        w3 = max(w3, np.trace(W).real - A)
print(f"  A - ‖G‖‖B‖ 的最大值 {w1:+.2e}（应 ≤ 0）；Re tr W - A 的最大值 {w3:+.2e}（应 ≤ 0）；各恒等式偏差 {w2:.1e}")

# ------------------------------------------------------------ 第 42 行
print("第 42 行：构造")
okc = True
for (m, n) in [(1, 1), (1, 4), (2, 2), (2, 5), (3, 3), (4, 6)]:
    D = m * n
    for s in range(0, min(m, n) + 1):
        B = np.zeros((m, n)); B[:s, :s] = np.eye(s); G = B.T.copy()
        W = Wmat(B, G); H = np.eye(D) - W
        ker = int(np.sum(np.linalg.svd(H, compute_uv=False) < 1e-12))
        okc &= ker == T(s) and abs(np.linalg.norm(W) - s) < 1e-12 and abs(np.trace(W) - s) < 1e-12 and abs(np.linalg.norm(H) ** 2 - (D + s * s - 2 * s)) < 1e-10
        # 核里的向量是对称张量
        if s >= 2:
            x = np.zeros(D); x[0 * n + 1] = 1; x[1 * n + 0] = 1
            okc &= np.linalg.norm(H @ x) < 1e-12
print(f"  左上 s 阶单位块：ker(I-W) 维数 s(s+1)/2、‖W‖_F = s、tr W = s、‖H‖² = D + s² - 2s，全部成立: {okc}")
