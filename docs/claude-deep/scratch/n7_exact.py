# -*- coding: utf-8 -*-
"""N=7 的精确核对：p_7(x) = 8 * prod_{a in NR}(x - zeta^a u) * prod_{a in QR}(x - zeta^a / u)，
其中 zeta = e^{2 pi i/7}，u = (-3 + i sqrt 7)/4，QR = {1,2,4}，NR = {3,5,6}。
做法：在 Q(sqrt(-7)) 里用高斯周期。eta = zeta + zeta^2 + zeta^4 = (-1 + i sqrt 7)/2，
prod_{a in QR}(y - zeta^a) = y^3 - eta y^2 + conj(eta) y - 1，NR 的情形取共轭。
"""
import sympy as sp
x, y = sp.symbols('x y')
s = sp.sqrt(-7)
eta = (-1 + s) / 2
etab = (-1 - s) / 2
# 先核对高斯周期公式：两个三次式之积应为 (y^7-1)/(y-1)
QRp = y**3 - eta * y**2 + etab * y - 1
NRp = y**3 - etab * y**2 + eta * y - 1
assert sp.expand(QRp * NRp - sp.cancel((y**7 - 1) / (y - 1))) == 0
# 数值确认 eta 对应 QR（而不是 NR）
z = sp.exp(2 * sp.pi * sp.I / 7)
assert abs(sp.N(z + z**2 + z**4 - eta, 30)) < 1e-25
u = (-3 + s) / 4
# prod_{a in NR}(x - zeta^a u) = u^3 NRp(x/u)；prod_{a in QR}(x - zeta^a/u) = u^-3 QRp(x u)
P = sp.expand(sp.simplify(8 * (u**3 * NRp.subs(y, x / u)) * (u**-3 * QRp.subs(y, x * u))))
P = sp.Poly(sp.nsimplify(sp.expand(P)), x)
print("乘积 =", P.as_expr())
target = 8*x**6 - 20*x**5 + 36*x**4 - 41*x**3 + 36*x**2 - 20*x + 8
print("与 p_7 相等:", sp.expand(P.as_expr() - target) == 0)
print("|u| = 1:", sp.simplify(u * sp.conjugate(u)), "；u 的极小多项式 2x^2+3x+2，首项系数 2 => 不是代数整数 => 不是单位根")
