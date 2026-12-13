# -*- coding: utf-8 -*-
"""两项之和对交叉恒等张量的保真度：数值实验。

Y_{abcd} = δ_{ac} δ_{bd}，a,c ∈ [d1]，b,d ∈ [d2]。
X_{abcd} = A_{ab} C_{cd} + B_{ad} D_{cb}。
F = |<Y,X>|^2 / (|Y|^2 |X|^2)。声称 sup F = 4/(d1 d2)（d1,d2 >= 2）。

(1) 交替最小二乘 + 多起点：sup F 的数值。
(2) 构造：A=C=I_2，B=D=J 嵌入前两个指标。
证明各步的核查在 one_branch_pair_proofcheck.py。
"""
import itertools
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261214)
def rc(*shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)

def Ytensor(d1, d2):
    return np.einsum('ac,bd->abcd', np.eye(d1), np.eye(d2)).astype(complex)

def build_X(A, B, C, D):
    return np.einsum('ab,cd->abcd', A, C) + np.einsum('ad,cb->abcd', B, D)

def fidelity(A, B, C, D):
    d1, d2 = A.shape
    X = build_X(A, B, C, D)
    return abs(np.vdot(Ytensor(d1, d2), X)) ** 2 / (d1 * d2 * np.vdot(X, X).real)

def design_AB(C, D):
    d1, d2 = C.shape
    I1, I2 = np.eye(d1), np.eye(d2)
    L1 = np.einsum('ax,by,cd->abcdxy', I1, I2, C).reshape(d1 * d2 * d1 * d2, d1 * d2)
    L2 = np.einsum('ax,dy,cb->abcdxy', I1, I2, D).reshape(d1 * d2 * d1 * d2, d1 * d2)
    return np.hstack([L1, L2])

def design_CD(A, B):
    d1, d2 = A.shape
    I1, I2 = np.eye(d1), np.eye(d2)
    M1 = np.einsum('ab,cx,dy->abcdxy', A, I1, I2).reshape(d1 * d2 * d1 * d2, d1 * d2)
    M2 = np.einsum('ad,cx,by->abcdxy', B, I1, I2).reshape(d1 * d2 * d1 * d2, d1 * d2)
    return np.hstack([M1, M2])

def S_direct(C, D):
    """sup over (A,B) of |<Y,X>|^2/|X|^2 = |P_W Y|^2，用最小二乘直接算。"""
    d1, d2 = C.shape
    L = design_AB(C, D)
    y = Ytensor(d1, d2).ravel()
    coef = np.linalg.lstsq(L, y, rcond=None)[0]
    proj = L @ coef
    return np.vdot(proj, proj).real, coef[:d1 * d2].reshape(d1, d2), coef[d1 * d2:].reshape(d1, d2)

def blocks(C, D):
    C = C / np.linalg.norm(C); D = D / np.linalg.norm(D)
    Z = C.conj().T @ D; P = C.conj().T @ C; R = D.conj().T @ D
    return C, D, Z, P, R

def S_formula(C, D):
    C, D, Z, P, R = blocks(C, D)
    d2 = C.shape[1]
    G = np.block([[np.eye(d2), Z.T], [Z.conj(), np.eye(d2)]])
    N = np.block([[P, Z], [Z.conj().T, R]])
    return np.trace(np.linalg.solve(G, N)).real

def principal_blocks(C, D):
    """W = Z^T 的奇异对 (x_k, y_k)；返回 sigma_k, P_k, R_k, zeta_k, f_k。"""
    C, D, Z, P, R = blocks(C, D)
    U, s, Vh = np.linalg.svd(Z.T)
    out = []
    for k in range(len(s)):
        x = U[:, k]; y = Vh[k].conj()
        Pk = np.linalg.norm(C @ x) ** 2; Rk = np.linalg.norm(D @ y) ** 2
        zeta = np.vdot(C @ x, D @ y)
        fk = (Pk + Rk - 2 * s[k] * zeta.real) / (1 - s[k] ** 2)
        out.append((s[k], Pk, Rk, zeta, fk))
    return out

def als(d1, d2, iters=400):
    C, D = rc(d1, d2), rc(d1, d2)
    y = Ytensor(d1, d2).ravel()
    for _ in range(iters):
        coef = np.linalg.lstsq(design_AB(C, D), y, rcond=None)[0]
        A, B = coef[:d1 * d2].reshape(d1, d2), coef[d1 * d2:].reshape(d1, d2)
        coef = np.linalg.lstsq(design_CD(A, B), y, rcond=None)[0]
        C, D = coef[:d1 * d2].reshape(d1, d2), coef[d1 * d2:].reshape(d1, d2)
    return fidelity(A, B, C, D), (A, B, C, D)

# ---------------------------------------------------------------- (1)
print("(1) 多起点交替最小二乘：sup F 的数值")
print("    d1 d2 | 最大 F(数值) | 4/(d1 d2) | min(d1,2)min(d2,2)/(d1 d2) | 起点数 | 达到最大值(1e-6 内)的起点数")
best_cfg = {}
for d1, d2 in itertools.product(range(1, 5), repeat=2):
    nstart = 60
    vals = []
    best = (-1, None)
    for _ in range(nstart):
        f, cfg = als(d1, d2, iters=300 if d1 * d2 <= 9 else 400)
        vals.append(f)
        if f > best[0]:
            best = (f, cfg)
    best_cfg[(d1, d2)] = best
    vals = np.array(vals)
    claim = 4 / (d1 * d2)
    gen = min(d1, 2) * min(d2, 2) / (d1 * d2)
    print(f"    {d1}  {d2}  | {vals.max():.9f} | {claim:.9f} | {gen:.9f} | {nstart} | {(vals > vals.max() - 1e-6).sum()}")

# 从 ALS 的最好点出发再用 BFGS 精修（只对 d1,d2 >= 2）
print("    BFGS 精修（从最好的起点出发，目标是 S(C,D) 的直接最小二乘值）：")
for (d1, d2), (f, (A, B, C, D)) in best_cfg.items():
    if d1 < 2 or d2 < 2:
        continue
    def obj(v):
        n = d1 * d2
        Cc = (v[:n] + 1j * v[n:2 * n]).reshape(d1, d2); Dd = (v[2 * n:3 * n] + 1j * v[3 * n:]).reshape(d1, d2)
        return -S_direct(Cc, Dd)[0] / (d1 * d2)
    v0 = np.concatenate([C.real.ravel(), C.imag.ravel(), D.real.ravel(), D.imag.ravel()])
    res = minimize(obj, v0, method='BFGS', options={'gtol': 1e-10, 'maxiter': 200})
    print(f"      d1={d1}, d2={d2}: F = {-res.fun:.12f}，4/(d1 d2) = {4/(d1*d2):.12f}，差 = {-res.fun - 4/(d1*d2):+.2e}")

# ---------------------------------------------------------------- (2)
print("\n(2) 构造：A=C=I_2，B=D=J 嵌入前两个指标")
J = np.array([[0, 1], [-1, 0]], dtype=complex)
for d1, d2 in [(2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (5, 7)]:
    A = np.zeros((d1, d2), complex); A[:2, :2] = np.eye(2); Cm = A.copy()
    B = np.zeros((d1, d2), complex); B[:2, :2] = J; Dm = B.copy()
    X = build_X(A, B, Cm, Dm)
    target = np.zeros((d1, d2, d1, d2), complex)
    target[:2, :2, :2, :2] = Ytensor(2, 2)
    print(f"    d1={d1}, d2={d2}: X 等于截断的恒等张量: {np.allclose(X, target)}；F·d1·d2 = {fidelity(A, B, Cm, Dm) * d1 * d2:.12f}")
# 另一种取法：A=C=J，B=D=I
A = J.copy(); B = np.eye(2, dtype=complex)
print("    d1=d2=2，A=C=J，B=D=I: F =", round(fidelity(A, B, A, B), 12))
