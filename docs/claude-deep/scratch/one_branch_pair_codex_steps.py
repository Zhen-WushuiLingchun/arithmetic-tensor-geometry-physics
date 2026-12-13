# -*- coding: utf-8 -*-
"""逐步核对 notes/one-branch-pair.md（提交 994c2ee）上界证明里的每个等式和不等式。

记号照那份笔记：|A|_F = |B|_F = 1，A^† B = L diag(s_i) R^†，l_i, r_i 是 L, R 的列，
u_i = A ⊗ conj(r_i)（放在 d），v_i = B ⊗ conj(l_i)（放在 b），
x_i = A conj(r_i)，y_i = B conj(l_i)。
"""
import numpy as np

rng = np.random.default_rng(994)
def rc(*shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)

mx = dict(orth=0.0, cross=0.0, slice_=0.0, sum_p=0.0, f_formula=0.0, decomp=0.0, sv=0.0, perp=0.0,
          EQ=-np.inf, zz=0.0, expand=-np.inf, last=-np.inf, total=-np.inf, claim=-np.inf, sum_s=0.0, total_f=0.0,
          mineq=0.0, slice_bound=-np.inf)
ncase = 0
for trial in range(4000):
    d1, d2 = rng.integers(1, 6), rng.integers(2, 6)
    A, B = rc(d1, d2), rc(d1, d2)
    mode = rng.integers(0, 4)
    if mode == 1:
        B = A + 0.1 * rc(d1, d2)
    elif mode == 2:
        B = A.conj() + 0.1 * rc(d1, d2)
    elif mode == 3 and d1 >= 2:
        A = np.zeros((d1, d2), complex); B = np.zeros((d1, d2), complex)
        A[:2, :2] = np.eye(2); B[:2, :2] = [[0, 1], [-1, 0]]
        A += 0.3 * rc(d1, d2); B += 0.3 * rc(d1, d2)
    A /= np.linalg.norm(A); B /= np.linalg.norm(B)
    L, s, Rh = np.linalg.svd(A.conj().T @ B)
    R = Rh.conj().T
    Y = np.einsum('ac,bd->abcd', np.eye(d1), np.eye(d2))
    U = [np.einsum('ab,d->abd', A, R[:, i].conj()) for i in range(d2)]
    V = [np.einsum('ad,b->abd', B, L[:, i].conj()) for i in range(d2)]
    # 标准正交与交叉内积
    for i in range(d2):
        for j in range(d2):
            mx['orth'] = max(mx['orth'], abs(np.vdot(U[i], U[j]) - (i == j)), abs(np.vdot(V[i], V[j]) - (i == j)))
            mx['cross'] = max(mx['cross'], abs(np.vdot(U[i], V[j]) - (s[i] if i == j else 0)))
    sum_p = 0; total_f = 0
    for i in range(d2):
        l, r = L[:, i], R[:, i]
        x = A @ r.conj(); y = B @ l.conj()
        # 与各片 Y_c 的内积
        ipu = np.array([np.vdot(U[i], Y[:, :, c, :]) for c in range(d1)])
        ipv = np.array([np.vdot(V[i], Y[:, :, c, :]) for c in range(d1)])
        mx['slice_'] = max(mx['slice_'], np.abs(ipu - x.conj()).max(), np.abs(ipv - y.conj()).max())
        p = np.linalg.norm(x) ** 2 + np.linalg.norm(y) ** 2
        sum_p += p
        si = s[i]
        if si > 1 - 1e-9:
            continue
        f = (p - 2 * si * np.vdot(x, y).real) / (1 - si ** 2)
        # 直接投影：两维块上的 Gram 求逆
        G = np.array([[1, si], [si, 1]])
        fd = sum((np.array([ipu[c], ipv[c]]).conj() @ np.linalg.solve(G, np.array([ipu[c], ipv[c]]))).real for c in range(d1))
        mx['f_formula'] = max(mx['f_formula'], abs(f - fd))
        total_f += f
        # 分解
        a0 = A @ l; b0 = B @ r
        m = np.vdot(l, r.conj()); m2 = np.vdot(r, l.conj())
        mx['mineq'] = max(mx['mineq'], abs(m - m2))
        h = abs(m) ** 2; n = np.sqrt(max(1 - h, 0))
        if n > 1e-7:
            lp = (r.conj() - m * l) / n; rp = (l.conj() - m * r) / n
        else:
            lp = np.zeros(d2, complex); rp = np.zeros(d2, complex)
        xp = A @ lp; yp = B @ rp
        mx['decomp'] = max(mx['decomp'], np.abs(x - (m * a0 + n * xp)).max(), np.abs(y - (m * b0 + n * yp)).max())
        mx['sv'] = max(mx['sv'], abs(np.vdot(a0, b0) - si))
        mx['perp'] = max(mx['perp'], abs(np.vdot(xp, b0)), abs(np.vdot(yp, a0)))
        E = np.linalg.norm(a0) ** 2 + np.linalg.norm(b0) ** 2
        Q = np.linalg.norm(xp) ** 2 + np.linalg.norm(yp) ** 2
        z = np.linalg.norm(a0 - b0)
        mx['EQ'] = max(mx['EQ'], E + Q - 2)
        mx['zz'] = max(mx['zz'], abs(z ** 2 - (E - 2 * si)))
        lhs = si * p - 2 * np.vdot(x, y).real
        rhs = h * si * (E - 2) + (1 - h) * (1 + si) * Q + 2 * si * np.sqrt(h * (1 - h)) * z * np.sqrt(2 * Q)
        mx['expand'] = max(mx['expand'], lhs - rhs)
        mx['last'] = max(mx['last'], 2 * si * np.sqrt(h * (1 - h)) * z * np.sqrt(2 * Q) - (1 + si) * (h * Q + z ** 2))
        mx['total'] = max(mx['total'], rhs - (1 + si) * (Q + z ** 2), (1 + si) * (Q + z ** 2) - 2 * (1 - si ** 2))
        mx['claim'] = max(mx['claim'], f - p - 2 * si)
        mx['slice_bound'] = max(mx['slice_bound'], np.linalg.norm(x - y) ** 2 - 4 * (1 - si))
        ncase += 1
    mx['sum_p'] = max(mx['sum_p'], abs(sum_p - 2))
    mx['sum_s'] = max(mx['sum_s'], s.sum())
    mx['total_f'] = max(mx['total_f'], total_f)

print(f"4000 组 (A,B)，d1 ∈ 1..5，d2 ∈ 2..5，共 {ncase} 个 s_i<1 的块")
print(f"  u_i、v_i 各自标准正交，偏差                 {mx['orth']:.1e}")
print(f"  <u_i, v_j> = s_i δ_ij，偏差                 {mx['cross']:.1e}")
print(f"  与各片 Y_c 的内积 = conj(x_i), conj(y_i)，偏差 {mx['slice_']:.1e}")
print(f"  sum p_i = 2，偏差                           {mx['sum_p']:.1e}")
print(f"  f_i 的公式与 Gram 求逆的直接投影，偏差       {mx['f_formula']:.1e}")
print(f"  m 的两种写法相等，偏差                      {mx['mineq']:.1e}")
print(f"  x = m a0 + n x'，y = m b0 + n y'，偏差       {mx['decomp']:.1e}")
print(f"  <a0,b0> = s，偏差                           {mx['sv']:.1e}")
print(f"  x' ⊥ b0，y' ⊥ a0，偏差                      {mx['perp']:.1e}")
print(f"  E + Q <= 2：max (E+Q-2) =                   {mx['EQ']:+.1e}")
print(f"  z^2 = E - 2s，偏差                          {mx['zz']:.1e}")
print(f"  展开式：max (左 - 右) =                      {mx['expand']:+.2e}")
print(f"  末项 <= (1+s)(hQ+z^2)：max 差 =              {mx['last']:+.2e}")
print(f"  合计 <= (1+s)(Q+z^2) <= 2(1-s^2)：max 差 =   {mx['total']:+.2e}")
print(f"  断言 f_i <= p_i + 2 s_i：max 差 =            {mx['claim']:+.2e}")
print(f"  sum s_i <= 1：max =                         {mx['sum_s']:.6f}")
print(f"  sum f_i 的最大值 =                          {mx['total_f']:.6f}")
print(f"  另一条块界 |x_i - y_i|^2 <= 4(1 - s_i)：max 差 = {mx['slice_bound']:+.2e}")
