# -*- coding: utf-8 -*-
"""手征能层：算符层面的核查（第一阶段）。

G. Heisenberg 的带荷 Fock 模（a_0 = α，Δ = α²/2）上，逐个系数检查
       sum_j (-1)^j C(L,j) ( a[z^{-s-h-h'+j}] b[w^{s-j}] - b[w^{s-j}] a[z^{-s-h-h'+j}] ) = B(a,b) · 1 ,
   其中 a, b 跑遍权 1..H 的全部态（含后裔），L = h + h' - 1，s 取若干整数。
   同时记录两种次序里中间态实际出现的能量范围，与表中的上界 E+H+s、E+H-s-1 对照。
H. Virasoro（一般 c）：B 在权 ≤ 6 上的行列式，作为 c 的多项式；与 Gram 行列式比较。
I. 等权方块的定号性（Heisenberg）。
"""
import itertools, math
import numpy as np
import sympy as sp

# ---------------------------------------------------------------- Fock 空间
def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest

def gbinom(x, k):
    r = 1.0
    for i in range(k):
        r *= (x - i) / (i + 1)
    return r

class Fock:
    def __init__(self, Emax, alpha):
        self.Emax = Emax; self.alpha = alpha
        self.basis = [lam for e in range(Emax + 1) for lam in partitions(e)]
        self.index = {lam: i for i, lam in enumerate(self.basis)}
        self.energy = np.array([sum(l) for l in self.basis])
        N = len(self.basis)
        self.Cr = {}; self.An = {}
        for n in range(1, Emax + 1):
            C = np.zeros((N, N)); A = np.zeros((N, N))
            for i, lam in enumerate(self.basis):
                if sum(lam) + n <= Emax:
                    C[self.index[tuple(sorted(lam + (n,), reverse=True))], i] = 1.0
                m = lam.count(n)
                if m:
                    l = list(lam); l.remove(n)
                    A[self.index[tuple(l)], i] = n * m
            self.Cr[n] = C; self.An[n] = A
        self.I = np.eye(N)
        self._cache = {}

    def nord(self, ms):
        """:a_{m_1} ... a_{m_k}:（湮灭算符在右）。"""
        M = self.I
        coef = 1.0
        for m in ms:
            if m == 0:
                coef *= self.alpha
        if coef == 0.0:
            return None
        for m in ms:                 # 先乘湮灭
            if m > 0:
                if m > self.Emax:
                    return None
                M = self.An[m] @ M
        for m in ms:
            if m < 0:
                if -m > self.Emax:
                    return None
                M = self.Cr[-m] @ M
        return coef * M

    def mode(self, lam, b):
        """[z^b] Y(a_{-n_1} ... a_{-n_k} 1, z)，n = lam。能量改变 b + |lam|。"""
        key = (lam, b)
        if key in self._cache:
            return self._cache[key]
        k = len(lam); target = -b - sum(lam)
        N = len(self.basis); out = np.zeros((N, N))
        rng = range(-self.Emax, self.Emax + 1)
        for ms in itertools.product(rng, repeat=k - 1):
            last = target - sum(ms)
            if abs(last) > self.Emax:
                continue
            full = ms + (last,)
            c = 1.0
            for m, n in zip(full, lam):
                c *= gbinom(-m - 1, n - 1)
            if c == 0.0:
                continue
            M = self.nord(full)
            if M is not None:
                out += c * M
        self._cache[key] = out
        return out

def perm(M):
    n = len(M)
    if n == 0:
        return 1
    return sum(math.prod(M[i][s[i]] for i in range(n)) for s in itertools.permutations(range(n)))

def B_wick(lam, mu):
    if len(lam) != len(mu):
        return 0
    return perm([[(-1) ** (p - 1) * p * math.comb(p + q - 1, q - 1) for q in mu] for p in lam])

print("G. 带荷 Fock 模上的最高极点等式（逐系数）")
H, E = 3, 2
svals = [-2, -1, 0, 1, 2, 5]
Emax = E + H + 2 + 1
alpha = 0.7
F = Fock(Emax, alpha)
fields = [lam for h in range(1, H + 1) for lam in partitions(h)]
low = np.where(F.energy <= E)[0]
worst = 0.0; nchecks = 0
via_plus = {s: -1 for s in svals}; via_minus = {s: -1 for s in svals}
for s in svals:
    if E + H + abs(s) > Emax:
        # 只检查中间能量不超出截断的那一种次序是否自洽：这里直接跳过过大的 s，另作单独检查
        continue
    for a in fields:
        for b in fields:
            h, hp = sum(a), sum(b); L = h + hp - 1
            tot = np.zeros((len(low), len(low)))
            for j in range(L + 1):
                u = (-1) ** j * math.comb(L, j)
                A = F.mode(a, -s - h - hp + j); Bm = F.mode(b, s - j)
                # 第一种次序：先 b 后 a
                mid = Bm[:, low]
                rows = np.where(np.abs(mid).sum(axis=1) > 1e-12)[0]
                if len(rows):
                    via_plus[s] = max(via_plus[s], int(F.energy[rows].max()))
                tot += u * (A @ mid)[low, :]
                mid2 = A[:, low]
                rows = np.where(np.abs(mid2).sum(axis=1) > 1e-12)[0]
                if len(rows):
                    via_minus[s] = max(via_minus[s], int(F.energy[rows].max()))
                tot -= u * (Bm @ mid2)[low, :]
            err = np.abs(tot - B_wick(a, b) * np.eye(len(low))).max()
            worst = max(worst, err); nchecks += 1
print(f"  H = {H}（{len(fields)} 个场，含后裔），E = {E}（{len(low)} 个态），a_0 = {alpha}，截断 E_max = {Emax}（{len(F.basis)} 维）")
print(f"  s ∈ {[s for s in svals if E + H + abs(s) <= Emax]}：共 {nchecks} 组 (a, b, s)，等式两边之差的最大值 {worst:.2e}")
for s in svals:
    if E + H + abs(s) <= Emax:
        print(f"    s = {s:+d}：第一种次序中间态最高能量 {via_plus[s]}（上界 E+H+s = {E + H + s}）；第二种次序 {via_minus[s]}（上界 E+H-s-1 = {E + H - s - 1}）")

# s 很大时第二种次序整体为零：只剩一种次序
s = E + H
Emax2 = 2 * (E + H)
F2 = Fock(Emax2, alpha)
low2 = np.where(F2.energy <= E)[0]
worst2 = 0.0; second = 0.0
for a in fields:
    for b in fields:
        h, hp = sum(a), sum(b); L = h + hp - 1
        tot = np.zeros((len(low2), len(low2)))
        for j in range(L + 1):
            u = (-1) ** j * math.comb(L, j)
            A = F2.mode(a, -s - h - hp + j); Bm = F2.mode(b, s - j)
            tot += u * (A @ Bm[:, low2])[low2, :]
            second = max(second, np.abs(A[:, low2]).max())
        worst2 = max(worst2, np.abs(tot - B_wick(a, b) * np.eye(len(low2))).max())
print(f"  s = E + H = {s}：第二种次序先作用的系数在低能态上的最大矩阵元 {second:.1e}；只用第一种次序，等式之差 {worst2:.2e}（截断 {Emax2}，{len(F2.basis)} 维）")

# ---------------------------------------------------------------- I
print("\nI. Heisenberg：等权方块的定号性")
for h in range(1, 8):
    bas = list(partitions(h))
    M = np.array([[(-1) ** h * (-1) ** len(l) * B_wick(l, m) for m in bas] for l in bas], dtype=float)
    ev = np.linalg.eigvalsh((M + M.T) / 2)
    print(f"  权 {h}：{len(bas)} 阶，(-1)^h B(θa, b) 的对称性误差 {np.abs(M - M.T).max():.1e}，最小本征值 {ev.min():.4f}，最大 {ev.max():.1f}")

# ---------------------------------------------------------------- H
print("\nH. Virasoro（一般 c）：权 ≤ 6 的 B 与 Gram 行列式")
c = sp.symbols('c')
def padd(d, k, v):
    v = sp.expand(v)
    if v != 0:
        d[k] = sp.expand(d.get(k, 0) + v)
        if d[k] == 0:
            del d[k]
def actL(m, vec):
    """L_m 作用在 {(n_1 ≥ ... ≥ n_k ≥ 2): 系数} 上（真空模，L_{-1} 1 = 0）。"""
    out = {}
    for mono, co in vec.items():
        for k2, v2 in actL_mono(m, mono).items():
            padd(out, k2, co * v2)
    return out
_memo = {}
def actL_mono(m, mono):
    key = (m, mono)
    if key in _memo:
        return _memo[key]
    res = {}
    if not mono:
        if m <= -2:
            res = {(-m,): sp.Integer(1)}
    elif m <= -2 and -m >= mono[0]:
        res = {(-m,) + mono: sp.Integer(1)}
    else:
        n1 = mono[0]; rest = mono[1:]
        # L_m L_{-n1} X = L_{-n1} L_m X + (m + n1) L_{m - n1} X + (c/12)(m³ - m) δ_{m,n1} X
        for k2, v2 in actL_mono(m, rest).items():
            for k3, v3 in actL_mono(-n1, k2).items():
                padd(res, k3, v2 * v3)
        if m + n1 != 0:
            for k2, v2 in actL_mono(m - n1, rest).items():
                padd(res, k2, (m + n1) * v2)
        if m == n1:
            padd(res, rest, c / 12 * (m ** 3 - m))
    _memo[key] = res
    return res
def vbasis(h):
    return [p for p in partitions(h) if all(x >= 2 for x in p)]
def gram(u, v):
    """Shapovalov 型：(L_{-n_1}...L_{-n_k}1, v) = (1, L_{n_k}...L_{n_1} v)。"""
    vec = {v: sp.Integer(1)}
    for n in u:
        vec = actL(n, vec)
    return vec.get((), 0)
def expL(m, vec, nmax):
    out = dict(vec); term = dict(vec)
    for k in range(1, nmax + 1):
        term = {kk: vv / k for kk, vv in actL(m, term).items()}
        if not term:
            break
        for kk, vv in term.items():
            padd(out, kk, vv)
    return out
Hv = 6
vb = [m for h in range(2, Hv + 1) for m in vbasis(h)]
G = sp.Matrix(len(vb), len(vb), lambda i, j: gram(vb[i], vb[j]) if sum(vb[i]) == sum(vb[j]) else 0)
Bv = sp.zeros(len(vb), len(vb))
for i, u in enumerate(vb):
    st = expL(-1, expL(1, {u: sp.Integer(1)}, Hv), Hv)
    for j, v in enumerate(vb):
        val = 0
        for mono, co in st.items():
            if sum(mono) == sum(v):
                val += co * gram(mono, v)
        Bv[i, j] = sp.expand((-1) ** sum(u) * val)
detB = sp.factor(Bv.det()); detG = sp.factor(G.det())
print(f"  基（权 2..{Hv}）：{vb}")
print("  det B =", detB)
print("  det Gram =", detG)
print("  det B / det Gram =", sp.simplify(detB / detG))
print("  直接算 ω_(3)ω、ω_(4)(L_-1 ω)：B(ω,ω) =", Bv[0, 0], "，B(ω, L_-3 1) =", Bv[0, 1], "（预期 c/2、2c）")
# 只留权恰为 4 的方块、以及权 4 与 6 的方块
for h in (4, 6):
    idx = [i for i, m in enumerate(vb) if sum(m) == h]
    print(f"  权恰为 {h} 的方块行列式：", sp.factor(Bv.extract(idx, idx).det()))
