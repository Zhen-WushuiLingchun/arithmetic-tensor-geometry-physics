# -*- coding: utf-8 -*-
"""一条自由支加一条秩一交叉支：第一阶段（独立推导）的数值核查。

指标 a,c ∈ [m]，b,d ∈ [n]，D = mn。AB|CD 展开下目标是 I_D/√D。
V_{ab,cd} = B_{ad} G_{bc}（B: m×n，G: n×m），按 AB|CD 展开成 D×D 矩阵 W，W(x⊗y) = By ⊗ Gx。
化简：p_* = D / min (‖I - W‖_F + ‖W‖_F)²，约束 rank(I - W) ≤ R，即 dim ker(I - W) ≥ K = D - R。
猜想并证明：s = 满足 s(s+1)/2 ≥ K 的最小整数；s ≤ min(m,n) 时 min = s + sqrt(D - 2s + s²)，否则不可行。

A. 谱：W² = BG ⊗ GB；det(zI - W) 的公式（含长方、奇异情形）；tr W = tr BG；Σ|β_i| ≤ ‖B‖‖G‖。
B. 一的代数重数公式的例子（一、负一、互逆对，实的和非实的）。
C. 可行性：min over (B,G) of  Σ(I - W 最小的 K 个奇异值)²。
D. 带罚函数的优化，与公式比较。
E. 构造与取等；与 pF ≤ (|a|² R + |b|²)/D 的比较。
"""
import itertools, math
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261214)

def Wmat(B, G):
    m, n = B.shape
    return np.einsum('ad,bc->abcd', B, G).reshape(m * n, m * n)

def crandn(*shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)

def T(s):
    return s * (s + 1) // 2

def s_of(K):
    s = 0
    while T(s) < K:
        s += 1
    return s

def formula_cost(m, n, K):
    D = m * n; s = s_of(K)
    if s > min(m, n):
        return None
    return s + math.sqrt(D - 2 * s + s * s)

# ============================================================ A
print("A. 谱的恒等式")
st = dict(w2=0.0, tr=0.0, cp=0.0, sc=-np.inf)
for (m, n) in ((2, 2), (2, 3), (3, 2), (3, 3), (1, 3), (3, 4), (4, 2)):
    for trial in range(40):
        B = crandn(m, n); G = crandn(n, m)
        if trial % 4 == 1:                       # 奇异 B
            B[:, 0] = 0
        if trial % 4 == 2 and min(m, n) > 1:     # 秩一的 G
            G = np.outer(crandn(n), crandn(m))
        W = Wmat(B, G)
        st['w2'] = max(st['w2'], np.abs(W @ W - np.kron(B @ G, G @ B)).max())
        st['tr'] = max(st['tr'], abs(np.trace(W) - np.trace(B @ G)))
        beta = np.linalg.eigvals(B @ G)
        q = max(m, n)
        bt = np.concatenate([beta, np.zeros(q - m)])
        for z in crandn(3):
            lhs = np.linalg.det(z * np.eye(m * n) - W) * z ** (q * q - m * n)
            rhs = np.prod(z - bt) * np.prod([z * z - bt[i] * bt[j] for i in range(q) for j in range(i + 1, q)])
            st['cp'] = max(st['cp'], abs(lhs - rhs) / max(1.0, abs(rhs)))
        st['sc'] = max(st['sc'], np.abs(beta).sum() - np.linalg.norm(B) * np.linalg.norm(G))
print(f"  W² = BG ⊗ GB，差 {st['w2']:.1e}；tr W = tr BG，差 {st['tr']:.1e}")
print(f"  z^(q²-mn) det(zI - W) = ∏(z - β_i) ∏_(i<j)(z² - β_i β_j)（β 补零到 q = max(m,n) 个），相对差 {st['cp']:.1e}")
print(f"  Σ|β_i| - ‖B‖_F‖G‖_F 的最大值 {st['sc']:+.3e}（应 ≤ 0）")

# ============================================================ B
print("\nB. 一的代数重数与几何重数（m = n，G = I，B = S diag(β) S^-1）")
def mult_one(betas, generic=True):
    k = len(betas)
    S = crandn(k, k) if generic else np.eye(k)
    Bm = S @ np.diag(betas) @ np.linalg.inv(S)
    W = Wmat(Bm, np.eye(k))
    ev = np.linalg.eigvals(W)
    alg = int(np.sum(np.abs(ev - 1) < 1e-5))
    sv = np.linalg.svd(np.eye(k * k) - W, compute_uv=False)
    geo = int(np.sum(sv < 1e-8 * max(1.0, sv[0])))
    return alg, geo
def predicted(betas):
    b = np.array(betas, dtype=complex)
    return int(np.sum(np.abs(b - 1) < 1e-12)) + sum(1 for i in range(len(b)) for j in range(i + 1, len(b)) if abs(b[i] * b[j] - 1) < 1e-12)
w = np.exp(0.7j)
examples = [("三个一", [1, 1, 1]), ("两个负一", [-1, -1]), ("三个负一", [-1, -1, -1]), ("实互逆对 2, 1/2", [2, 0.5]),
            ("非实互逆对 e^{0.7i}, e^{-0.7i}", [w, 1 / w]), ("非实互逆对 2i, -i/2", [2j, -0.5j]),
            ("2 一个、1/2 四个", [2, .5, .5, .5, .5]), ("一、负一、负一、互逆对", [1, -1, -1, 3, 1 / 3]), ("一、一、零", [1, 1, 0])]
for name, bs in examples:
    alg, geo = mult_one(bs)
    print(f"  {name}: 公式 {predicted(bs)}，数值代数重数 {alg}，几何重数 {geo}，Σ|β| = {np.abs(np.array(bs)).sum():.3f}")
# 非对角化的 BG：Jordan 块
J = np.array([[1, 1], [0, 1]], dtype=complex)
W = Wmat(J, np.eye(2)); ev = np.linalg.eigvals(W)
sv = np.linalg.svd(np.eye(4) - W, compute_uv=False)
print(f"  BG 为 Jordan 块 [[1,1],[0,1]]: 代数重数 {int(np.sum(np.abs(ev - 1) < 1e-3))}（公式 3），几何重数 {int(np.sum(sv < 1e-9))}")

# ============================================================ 优化工具
def unpack(x, m, n):
    k = m * n
    B = (x[:k] + 1j * x[k:2 * k]).reshape(m, n)
    G = (x[2 * k:3 * k] + 1j * x[3 * k:]).reshape(n, m)
    return B, G

def obj_grad(x, m, n, K, mu, with_cost=True):
    """f = [‖I-W‖ + ‖W‖] + mu * Σ(I-W 最小的 K 个奇异值)²，及其对实参数的梯度。"""
    D = m * n
    B, G = unpack(x, m, n)
    W = Wmat(B, G); M = np.eye(D) - W
    Uu, sv, Vh = np.linalg.svd(M)
    f = 0.0; GW = np.zeros((D, D), dtype=complex)
    if with_cost:
        nM = np.linalg.norm(M); nW = np.linalg.norm(W)
        f += nM + nW
        GW += -M / max(nM, 1e-300) + W / max(nW, 1e-300)
    if K > 0:
        idx = slice(D - K, D)
        f += mu * float(np.sum(sv[idx] ** 2))
        GW += -2 * mu * (Uu[:, idx] * sv[idx]) @ Vh[idx, :]
    GW4 = GW.reshape(m, n, m, n)
    gB = np.einsum('abcd,bc->ad', GW4, G.conj())
    gG = np.einsum('abcd,ad->bc', GW4, B.conj())
    g = np.concatenate([gB.real.ravel(), gB.imag.ravel(), gG.real.ravel(), gG.imag.ravel()])
    return f, g

def hK(x, m, n, K):
    B, G = unpack(x, m, n)
    sv = np.linalg.svd(np.eye(m * n) - Wmat(B, G), compute_uv=False)
    return float(np.sum(sv[m * n - K:] ** 2))

# 梯度自检
m, n, K = 2, 3, 2
x0 = rng.standard_normal(4 * m * n)
f0, g0 = obj_grad(x0, m, n, K, 3.0)
num = np.array([(obj_grad(x0 + 1e-6 * e, m, n, K, 3.0)[0] - obj_grad(x0 - 1e-6 * e, m, n, K, 3.0)[0]) / 2e-6 for e in np.eye(len(x0))])
print(f"\n梯度自检：解析梯度与差分之差 {np.abs(num - g0).max():.1e}")

# ============================================================ C
print("\nC. 可行性：min Σ(I - W 最小的 K 个奇异值)²（30 个起点，取最小）")
cases = [(1, 2), (1, 3), (2, 2), (2, 3), (3, 3)]
for (m, n) in cases:
    D = m * n; r0 = min(m, n); row = []
    for K in range(1, min(D, T(r0) + 2) + 1):
        best = np.inf
        for _ in range(30):
            x0 = rng.standard_normal(4 * D) * rng.choice([0.3, 1.0, 2.0])
            res = minimize(obj_grad, x0, args=(m, n, K, 1.0, False), jac=True, method='L-BFGS-B', options=dict(maxiter=4000, ftol=1e-16, gtol=1e-12))
            best = min(best, res.fun)
        row.append(f"K={K}: {best:.2e}")
    print(f"  (m,n)=({m},{n})，T(min(m,n)) = {T(r0)}： " + "； ".join(row))

# ============================================================ D
print("\nD. 带约束的最小代价 c = min (‖I-W‖_F + ‖W‖_F)，rank(I-W) ≤ R；罚函数逐级加大，60 个起点")
print("   (m,n) R  K  s | 公式 c      数值 c      残差 h_K   | p_* = D/c²")
results = {}
for (m, n) in [(2, 2), (2, 3), (3, 3), (1, 3)]:
    D = m * n; r0 = min(m, n)
    for R in range(D, 0, -1):
        K = D - R
        cf = formula_cost(m, n, K)
        if cf is None:
            print(f"   ({m},{n}) {R}  {K}  {s_of(K)} | 不可行（K > T(min(m,n)) = {T(r0)}）")
            continue
        best = (np.inf, None, None)
        for it in range(60):
            x = rng.standard_normal(4 * D) * rng.choice([0.2, 0.6, 1.0])
            for mu in (1.0, 10.0, 1e2, 1e3, 1e4, 1e5, 1e6):
                res = minimize(obj_grad, x, args=(m, n, K, mu, True), jac=True, method='L-BFGS-B', options=dict(maxiter=3000, ftol=1e-15, gtol=1e-10))
                x = res.x
            h = hK(x, m, n, K) if K > 0 else 0.0
            Bx, Gx = unpack(x, m, n); Wx = Wmat(Bx, Gx)
            c = np.linalg.norm(np.eye(D) - Wx) + np.linalg.norm(Wx)
            if h < 1e-9 and c < best[0]:
                best = (c, h, x)
        results[(m, n, R)] = best
        print(f"   ({m},{n}) {R}  {K}  {s_of(K)} | {cf:.8f}  {best[0]:.8f}  {best[1]:.1e}    | {D / cf ** 2:.6f}")

# 数值最优点的结构：BG 的谱
print("   数值最优点处 BG 的本征值（取几例）：")
for key in [(2, 2, 1), (2, 3, 3), (3, 3, 3), (3, 3, 6)]:
    c, h, x = results[key]
    Bx, Gx = unpack(x, key[0], key[1])
    ev = np.sort_complex(np.linalg.eigvals(Bx @ Gx))
    herm = np.linalg.norm(Wmat(Bx, Gx) - Wmat(Bx, Gx).conj().T)
    print(f"     (m,n,R)={key}: β = {np.round(ev, 5)}，‖W - W†‖ = {herm:.1e}，‖B‖‖G‖ = {np.linalg.norm(Bx) * np.linalg.norm(Gx):.6f}")

# ============================================================ E
print("\nE. 构造：B = 秩 s 的部分等距，G = B†")
for (m, n) in [(2, 2), (2, 3), (3, 3), (3, 5), (4, 4), (5, 7)]:
    D = m * n
    for s in range(0, min(m, n) + 1):
        Qm = np.linalg.qr(crandn(m, m))[0][:, :s]; Qn = np.linalg.qr(crandn(n, n))[0][:, :s]
        B = Qm @ Qn.conj().T; G = B.conj().T
        W = Wmat(B, G)
        sv = np.linalg.svd(np.eye(D) - W, compute_uv=False)
        ker = int(np.sum(sv < 1e-10)); cost = np.linalg.norm(np.eye(D) - W) + np.linalg.norm(W)
        ok = (ker == T(s)) and abs(cost - (s + math.sqrt(D - 2 * s + s * s))) < 1e-10 and np.linalg.norm(W - W.conj().T) < 1e-12
        if not ok:
            print("   构造不符：", m, n, s, ker, cost)
print("   全部 (m,n,s) 满足：W 为 Hermitian，dim ker(I-W) = s(s+1)/2，代价 = s + sqrt(D - 2s + s²)")
print("   p_*(R) 表（D/c²），以及在最优点处 (|a|² R + |b|²)/D：")
for (m, n) in [(2, 2), (2, 3), (3, 3)]:
    D = m * n; row = []
    for R in range(1, D + 1):
        cf = formula_cost(m, n, D - R)
        if cf is None:
            row.append(f"R={R}: 不可行"); continue
        s = s_of(D - R); nu = math.sqrt(D - 2 * s + s * s); a2 = nu / (nu + s)
        row.append(f"R={R}: {D / cf ** 2:.4f} (界 {(a2 * R + (1 - a2)) / D:.4f})")
    print(f"   ({m},{n}): " + "； ".join(row))
print("   m = n 时最小可行 R = n(n-1)/2 处的 p_*：", ", ".join(f"n={k}: {k * k / (k + math.sqrt(2 * k * (k - 1))) ** 2:.4f}" for k in (2, 3, 4, 8, 32, 1024)), f"；极限 3 - 2√2 = {3 - 2 * math.sqrt(2):.4f}")
