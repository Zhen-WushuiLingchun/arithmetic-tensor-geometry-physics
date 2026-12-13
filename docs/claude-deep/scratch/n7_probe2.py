# -*- coding: utf-8 -*-
"""N=7：找出相位之间全部整数关系，并用精确代数验证。"""
import mpmath as mp
import sympy as sp
mp.mp.dps = 80
N = 7
th = [mp.asin(mp.sin(2 * mp.pi * k / N) / mp.sqrt(2)) for k in (1, 2, 3)]
pi = mp.pi
for idx in ((0, 1), (0, 2), (1, 2)):
    vec = [th[i] for i in idx] + [pi]
    print("PSLQ", [i + 1 for i in idx], "+pi:", mp.pslq(vec, maxcoeff=10**8, maxsteps=10**6))
for i in range(3):
    print(f"PSLQ theta_{i+1}, pi:", mp.pslq([th[i], pi], maxcoeff=10**8, maxsteps=10**6))

# 精确：x_k = e^{2 i theta_k} 满足 x + 1/x = 1 + cos(4 pi k/7)
x = sp.symbols('x')
c = sp.symbols('c')
# c = 2cos(4πk/7) 是 c^3 + c^2 - 2c - 1 = 0 的根；x^2 - (1 + c/2) x + 1 = 0
res = sp.resultant(2 * x**2 - (2 + c) * x + 2, c**3 + c**2 - 2 * c - 1, c)
P = sp.Poly(sp.factor(res), x)
print("x=e^{2iθ} 的极小多项式候选:", sp.factor(res))
print("不可约:", P.is_irreducible, " 首项系数:", P.LC(), " 常数项:", P.TC())
print("系数 2-adic 赋值(升幂):", [sp.multiplicity(2, co) if co != 0 else None for co in P.all_coeffs()[::-1]])
# 数值检验 e^{i(2θ1+3θ2-θ3)} = -1 ?
z = mp.e ** (1j * (2 * th[0] + 3 * th[1] - th[2]))
print("exp(i(2θ1+3θ2-θ3)) =", mp.nstr(z, 30))
# 对 lambda_k = e^{iθ_k}：检验 lambda_1^2 lambda_2^3 / lambda_3 = -1
