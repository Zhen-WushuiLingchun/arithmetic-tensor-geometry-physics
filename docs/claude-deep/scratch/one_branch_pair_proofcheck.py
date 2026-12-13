# -*- coding: utf-8 -*-
"""两项之和的保真度上界：证明各步的数值核查。

记 |C|_F = |D|_F = 1，Z = C^* D，W = Z^T = sum_k sigma_k x_k y_k^*，
p_k = C x_k，r_k = D y_k。证明用到：

(a) sup_{A,B} |<Y,X>|^2/|X|^2 = S(C,D) = sum_k f_k，
    f_k = |p_k + r_k|^2 / (2(1+sigma_k)) + |p_k - r_k|^2 / (2(1-sigma_k))；
(b) |p_k ± r_k|^2 <= 4 (1 ± sigma_k)   （秩二切片的迹）；
(c) f_k <= |p_k|^2 + |r_k|^2 + 2 sigma_k；
(d) sum_k (|p_k|^2 + |r_k|^2) = 2，sum_k sigma_k <= 1。
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261214)
J = np.array([[0, 1], [-1, 0]], dtype=complex)
def rc(*shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)

def S_direct(C, D):
    d1, d2 = C.shape
    I1, I2 = np.eye(d1), np.eye(d2)
    L1 = np.einsum('ax,by,cd->abcdxy', I1, I2, C).reshape(-1, d1 * d2)
    L2 = np.einsum('ax,dy,cb->abcdxy', I1, I2, D).reshape(-1, d1 * d2)
    L = np.hstack([L1, L2])
    y = np.einsum('ac,bd->abcd', I1, I2).astype(complex).ravel()
    coef = np.linalg.lstsq(L, y, rcond=None)[0]
    proj = L @ coef
    return np.vdot(proj, proj).real

def blocks(C, D, tol=1e-10):
    C = C / np.linalg.norm(C); D = D / np.linalg.norm(D)
    W = (C.conj().T @ D).T
    U, s, Vh = np.linalg.svd(W)
    out = []
    for k in range(len(s)):
        x = U[:, k]; y = Vh[k].conj()
        p = C @ x; r = D @ y
        plus = np.linalg.norm(p + r) ** 2; minus = np.linalg.norm(p - r) ** 2
        f = plus / (2 * (1 + s[k])) + (minus / (2 * (1 - s[k])) if 1 - s[k] > tol else 0.0)
        out.append(dict(sigma=s[k], P=np.linalg.norm(p) ** 2 + np.linalg.norm(r) ** 2, plus=plus, minus=minus, f=f))
    return out

def sample(d1, d2, mode):
    C, D = rc(d1, d2), rc(d1, d2)
    if mode == 1:
        D = C + 0.1 * rc(d1, d2)
    elif mode == 2:
        u = rc(d1); C = np.outer(u, rc(d2)) + 0.05 * rc(d1, d2); D = np.outer(u, rc(d2)) + 0.05 * rc(d1, d2)
    elif mode == 3 and d1 >= 2 and d2 >= 2:
        C = np.zeros((d1, d2), complex); D = np.zeros((d1, d2), complex)
        C[:2, :2] = np.eye(2); D[:2, :2] = J
        C += 0.2 * rc(d1, d2); D += 0.2 * rc(d1, d2)
    elif mode == 4:
        D = C.conj() + 0.1 * rc(d1, d2)
    return C, D

# ---------------------------------------------------------------- 随机核查
st = dict(devS=0.0, b_plus=-np.inf, b_minus=-np.inf, c=-np.inf, sumsig=0.0, sumP=0.0, maxS=0.0, n=0, n_deg=0)
for _ in range(30000):
    d1, d2 = rng.integers(1, 6), rng.integers(1, 6)
    C, D = sample(d1, d2, rng.integers(0, 5))
    bl = blocks(C, D)
    S = sum(b['f'] for b in bl)
    Sd = S_direct(C, D)
    st['devS'] = max(st['devS'], abs(S - Sd)); st['maxS'] = max(st['maxS'], Sd / (min(d1, 2) * min(d2, 2)))
    for b in bl:
        st['b_plus'] = max(st['b_plus'], b['plus'] - 4 * (1 + b['sigma']))
        st['b_minus'] = max(st['b_minus'], b['minus'] - 4 * (1 - b['sigma']))
        st['c'] = max(st['c'], b['f'] - b['P'] - 2 * b['sigma'])
        st['n_deg'] += b['sigma'] > 1 - 1e-10
    st['sumsig'] = max(st['sumsig'], sum(b['sigma'] for b in bl))
    st['sumP'] = max(st['sumP'], abs(sum(b['P'] for b in bl) - 2))
    st['n'] += 1
print(f"随机核查 {st['n']} 组 (C,D)，d1,d2 ∈ 1..5，含近退化的取法：")
print(f"  (a) |sum_k f_k - S(直接最小二乘)| 最大 {st['devS']:.2e}；sigma=1 的块出现 {st['n_deg']} 次（都在 d1=1）")
print(f"  (b) max (|p+r|^2 - 4(1+sigma)) = {st['b_plus']:+.3e}；max (|p-r|^2 - 4(1-sigma)) = {st['b_minus']:+.3e}")
print(f"  (c) max (f_k - |p_k|^2 - |r_k|^2 - 2 sigma_k) = {st['c']:+.3e}")
print(f"  (d) |sum_k P_k - 2| 最大 {st['sumP']:.1e}；max sum_k sigma_k = {st['sumsig']:.6f}")
print(f"      max S / (min(d1,2) min(d2,2)) = {st['maxS']:.6f}")

# ---------------------------------------------------------------- 对抗搜索
def adv(d1, d2, which, nstart=30):
    n = d1 * d2
    def unpack(v):
        return (v[:n] + 1j * v[n:2 * n]).reshape(d1, d2), (v[2 * n:3 * n] + 1j * v[3 * n:]).reshape(d1, d2)
    def obj(v):
        bl = blocks(*unpack(v))
        if which == 'c':
            return -max(b['f'] - b['P'] - 2 * b['sigma'] for b in bl)
        if which == 'b':
            return -max(b['minus'] - 4 * (1 - b['sigma']) for b in bl)
        return -S_direct(*unpack(v))
    best = -np.inf
    for _ in range(nstart):
        res = minimize(obj, rng.standard_normal(4 * n), method='Nelder-Mead',
                       options={'maxiter': 4000, 'xatol': 1e-9, 'fatol': 1e-12})
        best = max(best, -res.fun)
    return best
print("\n对抗搜索（Nelder–Mead，30 个起点）：")
for d1, d2 in [(2, 2), (2, 3), (3, 2), (3, 3)]:
    print(f"  d1={d1}, d2={d2}: sup (|p-r|^2 - 4(1-sigma)) ≈ {adv(d1, d2, 'b'):+.2e}；"
          f"sup (f_k - P_k - 2 sigma_k) ≈ {adv(d1, d2, 'c'):+.2e}；sup S ≈ {adv(d1, d2, 'S'):.8f}")

# ---------------------------------------------------------------- 极值点上的各个量
print("\n极值点 C = I_2/√2, D = J/√2（嵌入 d1=d2=3）：")
C = np.zeros((3, 3), complex); D = np.zeros((3, 3), complex)
C[:2, :2] = np.eye(2) / np.sqrt(2); D[:2, :2] = J / np.sqrt(2)
for b in blocks(C, D):
    print(f"  sigma={b['sigma']:.4f}, |p|^2+|r|^2={b['P']:.4f}, |p+r|^2={b['plus']:.4f}, |p-r|^2={b['minus']:.4f}, f={b['f']:.4f}")
print("  S =", round(S_direct(C, D), 12))

# ---------------------------------------------------------------- 维数为 1 的情形
print("\n维数为 1：sup F 与 min(d1,2)·min(d2,2)/(d1 d2)")
for d1, d2 in [(1, 1), (1, 2), (1, 3), (1, 5), (2, 1), (3, 1), (5, 1)]:
    best = 0
    for _ in range(300):
        best = max(best, S_direct(rc(d1, d2), rc(d1, d2)))
    print(f"  d1={d1}, d2={d2}: 300 组随机 (C,D) 上 max S/(d1 d2) = {best/(d1*d2):.6f}；min(d1,2)min(d2,2)/(d1 d2) = {min(d1,2)*min(d2,2)/(d1*d2):.6f}；4/(d1 d2) = {4/(d1*d2):.4f}")
