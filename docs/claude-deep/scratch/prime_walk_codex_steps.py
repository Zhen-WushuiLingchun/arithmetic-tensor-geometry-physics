# -*- coding: utf-8 -*-
"""第二阶段：逐式核对 notes/prime-walk.md（提交 6172cca）。行号指该笔记的行号。

按 Codex 的约定：z = e^{2πi/p}，U_k = diag(z^k, z^-k) C，φ = 2πk/p，sin θ = √a sin φ。
"""
import math
import numpy as np
import sympy as sp

rng = np.random.default_rng(5)

def blocks(p, a):
    C = np.array([[math.sqrt(a), math.sqrt(1 - a)], [math.sqrt(1 - a), -math.sqrt(a)]], dtype=complex)
    z = np.exp(2j * np.pi / p)
    return C, [np.diag([z ** k, z ** (-k)]) @ C for k in range(p)]

def full_U(size, a):
    """位置基下的整步算符：先硬币，再按输出位移动。"""
    C = np.array([[math.sqrt(a), math.sqrt(1 - a)], [math.sqrt(1 - a), -math.sqrt(a)]])
    U = np.zeros((2 * size, 2 * size))
    for x in range(size):
        for cin in (0, 1):
            for cout in (0, 1):
                xn = (x + 1) % size if cout == 0 else (x - 1) % size
                U[2 * xn + cout, 2 * x + cin] += C[cout, cin]
    return U

# ------------------------------------------------------------ §1
print("§1（第 8–13 行）")
st = dict(var=0.0, tr=0.0, pos=0.0, blk=0.0, left_even=np.inf, right=-np.inf, left_odd=np.inf, oddQ=0.0, oddtr=0.0, oddlow=np.inf, Dodd=np.inf)
for p in (3, 5, 7, 11):
    for a in (0.5, 0.3, 0.8, 672 / 1345):
        C, Us = blocks(p, a)
        Ufull = full_U(p, a)
        v = rng.standard_normal(2) + 1j * rng.standard_normal(2); v /= np.linalg.norm(v)
        psi0 = np.zeros(2 * p, dtype=complex); psi0[:2] = v
        pw = [np.eye(2, dtype=complex) for _ in range(p)]
        Uq = np.eye(2 * p)
        phi1 = 2 * np.pi / p; th1 = math.asin(math.sqrt(a) * math.sin(phi1))
        low_odd = 2 * (1 - abs(math.cos(phi1)) / math.cos(th1)) / p ** 2
        for q in range(1, 201):
            pw = [Us[k] @ pw[k] for k in range(p)]
            Uq = Ufull @ Uq
            w = [m @ v for m in pw]
            L1 = 1 - np.linalg.norm(sum(w) / p) ** 2
            L2 = sum(np.linalg.norm(w[j] - w[k]) ** 2 for j in range(p) for k in range(j + 1, p)) / p ** 2
            L3 = sum(2 - np.trace(np.linalg.inv(pw[j]) @ pw[k]).real for j in range(p) for k in range(j + 1, p)) / p ** 2
            Lpos = 1 - np.linalg.norm((Uq @ psi0)[:2]) ** 2
            st['var'] = max(st['var'], abs(L1 - L2)); st['tr'] = max(st['tr'], abs(L1 - L3)); st['pos'] = max(st['pos'], abs(L1 - Lpos))
            D = np.linalg.norm(Uq - np.eye(2 * p), 2)
            st['right'] = max(st['right'], L1 - D ** 2)
            if q % 2 == 0:
                for k in range(1, p):
                    th = math.asin(math.sqrt(a) * math.sin(2 * np.pi * k / p))
                    M = pw[k] - np.eye(2)
                    st['blk'] = max(st['blk'], np.abs(M.conj().T @ M - 4 * math.sin(q * th / 2) ** 2 * np.eye(2)).max())
                st['left_even'] = min(st['left_even'], L1 * p ** 2 / D ** 2)
            else:
                st['left_odd'] = min(st['left_odd'], L1 * p ** 2 / D ** 2)
                st['Dodd'] = min(st['Dodd'], D)
                for k in range(1, p):
                    ph = 2 * np.pi * k / p; th = math.asin(math.sqrt(a) * math.sin(ph))
                    Q = (Us[k] - 1j * math.sin(th) * np.eye(2)) / math.cos(th)
                    st['oddQ'] = max(st['oddQ'], np.abs(pw[k] - (1j * math.sin(q * th) * np.eye(2) + math.cos(q * th) * Q)).max())
                    st['oddtr'] = max(st['oddtr'], abs(np.trace(C @ pw[k]) - 2 * math.cos(q * th) * math.cos(ph) / math.cos(th)))
                st['oddlow'] = min(st['oddlow'], L1 - low_odd)
print(f"  第 8 行：1 - ‖平均‖² 与两两距离之和，差 {st['var']:.1e}；与位置基直接演化，差 {st['pos']:.1e}")
print(f"  第 9 行：每项等于 2 - tr(U_j^-q U_k^q)，差 {st['tr']:.1e}")
print(f"  第 11 行：偶步块 (U_k^q - I)†(U_k^q - I) = 4 sin²(qθ/2) I，差 {st['blk']:.1e}")
print(f"  第 12 行：右半 L ≤ D²，max(L - D²) = {st['right']:+.2e}；左半 D²/p² ≤ L：偶步 min L p²/D² = {st['left_even']:.4f}，奇步 min L p²/D² = {st['left_odd']:.4f}")
print(f"  第 13 行：奇步 U_k^q = i sin(qθ) I + cos(qθ) Q，差 {st['oddQ']:.1e}；tr(C U_k^q) 公式，差 {st['oddtr']:.1e}；"
      f"奇步 min(L - 下界) = {st['oddlow']:+.4f}；奇步 min D = {st['Dodd']:.6f}")
# 奇步时左半不成立的例子
C, Us = blocks(3, 0.5)
best = (9, 0)
pw = [np.eye(2, dtype=complex)] * 3
for q in range(1, 4001):
    pw = [Us[k] @ pw[k] for k in range(3)]
    if q % 2:
        L = 1 - np.linalg.norm(sum(pw) / 3 @ np.array([1, 0])) ** 2
        if L < best[0]: best = (L, q)
print(f"  p = 3, a = 1/2：奇步 q = {best[1]} 时 L = {best[0]:.6f} < D²/p² = 4/9 = {4 / 9:.6f}，所以第 12 行的左半只对偶步成立")

# ------------------------------------------------------------ §2
print("\n§2（第 17–33 行）")
st2 = dict(t=0.0, disc=0.0)
for p in (3, 5, 7, 11, 13):
    for a in (0.5, 0.3, 672 / 1345):
        for k in range(1, (p - 1) // 2 + 1):
            ph = 2 * np.pi * k / p; th = math.asin(math.sqrt(a) * math.sin(ph))
            mu = np.exp(2j * th); h = 2 * math.cos(2 * ph)
            t = (mu + 1 / mu).real
            st2['t'] = max(st2['t'], abs(t - (2 + a * (h - 2))))
            st2['disc'] = max(st2['disc'], abs(t * t - 4 - a * a * (h - 2) * (h + 4 / a - 2)))
print(f"  第 18–19 行：t_k = 2 + a(h_k - 2)，差 {st2['t']:.1e}；t_k² - 4 = a²(h_k - 2)(h_k + 4/a - 2)，差 {st2['disc']:.1e}")
# 精确：在 Q(z) 里算
x = sp.symbols('x')
def cyclo(p):
    return sp.Poly(sum(x ** i for i in range(p)), x)
def red(expr, p):
    return sp.rem(sp.Poly(sp.expand(expr), x), cyclo(p)).as_expr()
ok20 = []; ok23 = []
P = [0, 1]
for _ in range(60):
    P.append(2 * P[-1] + P[-2])
for p in (3, 5, 7, 11, 13, 17, 19, 23):
    # (1 + z^2k)(1 + z^-2k) = 2 + h_k，范数为 1
    k = 1
    lhs = red((1 + x ** (2 * k)) * (1 + x ** (p - 2 * k)) - (2 + x ** (2 * k) + x ** (p - 2 * k)), p)
    nrm = sp.resultant(cyclo(p).as_expr(), 1 + x, x)
    ok20.append(lhs == 0 and abs(nrm) == 1)
    # 范数 N_{K/Q}(6 + h) = P_p：对 Q(z) 的范数是它的平方
    nrmM = sp.resultant(cyclo(p).as_expr(), 6 + x + x ** (p - 1), x)
    ok23.append(nrmM == P[p] ** 2 and P[p] % p == pow(2, (p - 1) // 2, p) and P[p] % 2 == 1)
print(f"  第 20 行：(1 + z^2k)(1 + z^-2k) = 2 + h_k 且 1 + z 的范数为 ±1，p ≤ 23: {all(ok20)}")
print(f"  第 23–25 行：N_(Q(z)/Q)(6 + h) = P_p²、P_p ≡ 2^((p-1)/2) (mod p)、P_p 为奇数，p ≤ 23: {all(ok23)}")
sqrt2 = sp.sqrt(2)
print("  第 25 行：(1 + √2)^7 =", sp.expand((1 + sqrt2) ** 7), "；239² + 1 - 2·13⁴ =", 239 ** 2 + 1 - 2 * 13 ** 4)
# 第 27 行：h_i - h_k 的因式分解
p = 11
okf = all(red((x ** (2 * i) - x ** (2 * k)) * (1 - x ** ((-2 * (i + k)) % p)) - (x ** (2 * i) + x ** ((-2 * i) % p) - x ** (2 * k) - x ** ((-2 * k) % p)), p) == 0
          for i in range(1, 6) for k in range(1, 6))
print(f"  第 27 行：h_i - h_k = (z^2i - z^2k)(1 - z^-2(i+k))，p = 11 全部 (i,k): {okf}")
# 第 27 行：对每个 p，找出 P_p 中指数为奇数的素因子，并核对它不整除 p
rows = []
for p in (3, 5, 11, 13, 17, 19, 23, 29, 31):
    f = sp.factorint(P[p])
    odd = [l for l, e in f.items() if e % 2 == 1]
    rows.append(f"{p}:{min(odd)}")
print("  第 27 行：P_p 中指数为奇数的最小素因子（p:ℓ）", " ".join(rows), "；P_7 =", sp.factorint(P[7]))
# 第 29–31 行：p = 7
p = 7
res = []
for k in (1, 2, 3):
    B = 1 + x ** k + x ** (2 * k) + x ** ((-2 * k) % 7)
    res.append(red(B ** 2 - (x ** k - x ** ((-k) % 7)) * B - 2, 7))
B1 = 1 + x + x ** 2 + x ** 5; B2 = 1 + x ** 2 + x ** 4 + x ** 3; B3 = 1 + x ** 3 + x ** 6 + x
print(f"  第 30 行：B_k² - (z^k - z^-k) B_k - 2（k = 1,2,3）= {res}；B_2 - z²B_1 = {red(B2 - x ** 2 * B1, 7)}；B_1 B_3 - 2z = {red(B1 * B3 - 2 * x, 7)}")
z = np.exp(2j * np.pi / 7)
C, Us = blocks(7, 0.5)
dev = []
for k in (1, 2, 3):
    Bk = 1 + z ** k + z ** (2 * k) + z ** (-2 * k)
    ev = np.linalg.eigvals(Us[k])
    dev.append(min(abs(ev - Bk / math.sqrt(2))))
print(f"  第 31 行：B_k/√2 到 U_k 的本征值的最小距离（k = 1,2,3）: {[f'{d:.1e}' for d in dev]}")
# 第 33 行：2p 格
okneg = True; dev2 = 0.0; devodd = 0.0; devD = 0.0
for p in (3, 5, 7):
    for a in (0.5, 0.3):
        Cm = np.array([[math.sqrt(a), math.sqrt(1 - a)], [math.sqrt(1 - a), -math.sqrt(a)]], dtype=complex)
        zz = np.exp(1j * np.pi / p)
        U2 = [np.diag([zz ** k, zz ** (-k)]) @ Cm for k in range(2 * p)]
        okneg &= all(np.allclose(U2[k + p], -U2[k]) for k in range(p))
        A1 = full_U(p, a); A2 = full_U(2 * p, a)
        X1 = np.eye(2 * p); X2 = np.eye(4 * p)
        for q in range(1, 41):
            X1 = A1 @ X1; X2 = A2 @ X2
            devD = max(devD, abs(np.linalg.norm(X1 - np.eye(2 * p), 2) - np.linalg.norm(X2 - np.eye(4 * p), 2)))
            if q % 2 == 0:
                dev2 = max(dev2, np.abs(X1[:2, :2] - X2[:2, :2]).max())
            else:
                devodd = max(devodd, np.abs(X2[:2, :2]).max())
print(f"  第 33 行：U_(k+p) = -U_k: {okneg}；偶步原点块与 p 格之差 {dev2:.1e}；奇步原点块 {devodd:.1e}；‖U^q - I‖ 两种环之差 {devD:.1e}")

# ------------------------------------------------------------ §3
print("\n§3（第 37–39 行）")
ok3 = True
for j in range(0, 200):
    N = 169 * (7 * j + 1) - 1
    a = sp.Rational(4 * N, 8 * N + 1)
    bp = 4 / a - 2
    nrm = bp ** 3 - bp ** 2 - 2 * bp + 1          # 有理数，分母 N³
    num, den = nrm.p, nrm.q
    inv = pow(den, -1, 169)
    ok3 &= (bp == 6 + sp.Rational(1, N) and N % 7 == 0 and (8 * N + 1) % 7 == 1 and math.gcd(8 * N + 1, 2 * N) == 1
            and (bp.p * pow(bp.q, -1, 169)) % 169 == 5 and (num * inv) % 169 == 91 and num % 13 == 0 and num % 169 != 0 and den % 13 != 0)
print(f"  j = 0..199：b′ = 6 + 1/N、7 | N、8N+1 ≡ 1 (mod 7)、gcd(8N+1, 2N) = 1、b′ ≡ 5 (mod 169)、范数 ≡ 91 (mod 169)、v_13 = 1: {ok3}")
h = sp.symbols('h')
m7 = sp.minimal_polynomial(2 * sp.cos(2 * sp.pi / 7), h)
bb = sp.symbols('bb')
print("  2cos(2π/7) 的最小多项式:", m7, "；N(b′ + h) =", sp.factor(sp.resultant(m7, bb + h, h)), "；5³ - 5² - 10 + 1 =", 5 ** 3 - 5 ** 2 - 10 + 1, "= 7·13")
# 13 上方恰有一个素理想整除 b′ + h_k：h 的最小多项式模 13 的根
roots13 = [r for r in range(13) if (r ** 3 + r ** 2 - 2 * r - 1) % 13 == 0]
print(f"  x³ + x² - 2x - 1 模 13 的根 {roots13}（完全分裂）；其中满足 5 + h ≡ 0 的: {[r for r in roots13 if (5 + r) % 13 == 0]}")

# ------------------------------------------------------------ §4
print("\n§4（第 43–45 行）")
worst = -np.inf; nd = 0.0
for p in (3, 5, 7):
    for a in (0.49, 0.5 - 3.7e-4, 0.52, 0.45):
        A0 = full_U(p, 0.5); A1 = full_U(p, a)
        dC = math.sqrt((math.sqrt(a) - 1 / math.sqrt(2)) ** 2 + (math.sqrt(1 - a) - 1 / math.sqrt(2)) ** 2)
        Ca = np.array([[math.sqrt(a), math.sqrt(1 - a)], [math.sqrt(1 - a), -math.sqrt(a)]])
        Ch = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
        nd = max(nd, abs(np.linalg.norm(Ca - Ch, 2) - dC))
        X0 = np.eye(2 * p); X1 = np.eye(2 * p)
        for q in range(1, 2001):
            X0 = A0 @ X0; X1 = A1 @ X1
            L0 = 1 - np.linalg.norm(X0[:2, 0]) ** 2; L1 = 1 - np.linalg.norm(X1[:2, 0]) ** 2
            worst = max(worst, abs(math.sqrt(max(L1, 0)) - math.sqrt(max(L0, 0))) - q * dC)
print(f"  第 44 行：max(|√L_a - √L_(1/2)| - q‖C(a) - C(1/2)‖) = {worst:+.2e}（应 ≤ 0）；第 45 行的范数公式，差 {nd:.1e}")
