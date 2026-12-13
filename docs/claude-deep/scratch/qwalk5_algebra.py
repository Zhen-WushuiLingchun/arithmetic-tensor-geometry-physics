# -*- coding: utf-8 -*-
"""五格点环上 Hadamard 量子行走：代数核查（精确，sympy）。

核对内容：
1. 演化算符 U = S (I ⊗ H) 的特征多项式及其在 Q 上的分解；
2. 非平凡扇区的本征值 λ 满足 4x^4 - 6x^3 + 9x^2 - 6x + 4 = 0（x = λ^2）；
3. 该多项式在 Q 上不可约，2-adic Newton 多边形斜率为 ±1；
4. cos(2θ_k) = cos^2(2πk/5)；
5. 整数矩阵 M = sqrt(2) U 的幂 M^t 的 2-adic 最小赋值，验证 U^t ≠ ±I。
"""
import sympy as sp

N = 5
x, lam = sp.symbols("x lambda")

# 基矢排序：|j, c>，j = 0..4 为格点，c = 0 (向右走)、1 (向左走)
# M = sqrt(2) * U，整数矩阵，元素为 0, ±1
M = sp.zeros(2 * N, 2 * N)
Hc = sp.Matrix([[1, 1], [1, -1]])
for j in range(N):
    for c_in in range(2):
        for c_out in range(2):
            amp = Hc[c_out, c_in]
            j_out = (j + 1) % N if c_out == 0 else (j - 1) % N
            M[2 * j_out + c_out, 2 * j + c_in] += amp

# 幺正性：M M^T = 2 I
assert M * M.T == 2 * sp.eye(2 * N)

# M 的特征多项式（整系数、首一），μ = sqrt(2) λ
mu = sp.symbols("mu")
chi = sp.factor(M.charpoly(mu).as_expr())
print("M = sqrt(2) U 的特征多项式分解：")
print("  ", chi)

# 换成 λ：μ = sqrt(2) λ。对每个不可约因子处理
# 直接验证：非平凡扇区 λ^2 = x 满足 4x^4 - 6x^3 + 9x^2 - 6x + 4 = 0
p = 4 * x**4 - 6 * x**3 + 9 * x**2 - 6 * x + 4
print("p(x) =", p)
print("p 在 Q 上的分解:", sp.factor_list(p))
print("p 在 Q 上不可约:", sp.Poly(p, x).is_irreducible)

# μ^2 = 2 λ^2 = 2x，故 q(μ) = 16 p(μ^2/2) 应整除 chi
q = sp.expand(16 * p.subs(x, mu**2 / 2))
print("q(mu) = 16 p(mu^2/2) =", sp.factor(q))
quo, rem = sp.div(sp.Poly(sp.expand(chi), mu), sp.Poly(q, mu))
print("chi / q 的商:", sp.factor(quo.as_expr()), "  余式:", rem.as_expr())

# 2-adic Newton 多边形
coeffs = sp.Poly(p, x).all_coeffs()[::-1]  # 升幂
vals = [sp.multiplicity(2, c) for c in coeffs]
print("p 的系数 (升幂):", coeffs, " 2-adic 赋值:", vals)
print("=> Newton 多边形顶点 (0,2),(2,0),(4,2)，斜率 -1,-1,+1,+1；"
      "x=λ^2 的四个根在 Q_2 的代数闭包里赋值为 +1,+1,-1,-1")

# y = x + 1/x 满足 4y^2 - 6y + 1 = 0
y = sp.symbols("y")
print("x^-2 p(x) 用 y=x+1/x 表示:", sp.factor(sp.simplify((p / x**2).subs(x, x)).expand()),
      " 对照 4y^2-6y+1 的根:", sp.solve(4 * y**2 - 6 * y + 1, y))
for k in (1, 2):
    c2 = sp.cos(2 * sp.pi * k / 5) ** 2
    print(f"  k={k}: cos^2(2πk/5) = {sp.nsimplify(sp.simplify(c2))},  y/2 候选 = (3∓√5)/8")

# 判别式：(y1^2-4)(y2^2-4) = 145/16，√145 不在 Q(√5) 中 => Galois 群为 D4（8 阶）
y1, y2 = sp.solve(4 * y**2 - 6 * y + 1, y)
print("(y1^2-4)(y2^2-4) =", sp.simplify((y1**2 - 4) * (y2**2 - 4)))
print("p 的 Galois 群阶数:", sp.Poly(p, x).galois_group()[0].order())

# U^t = 2^{-t/2} M^t。若 U^t = ±I 则 M^t = ±2^{t/2} I，M^t 的所有元素的最小 2-adic 赋值须为 t/2。
print("\nM^t 的元素最小 2-adic 赋值 v(t) 与 t/2 的比较：")
Mt = sp.eye(2 * N)
rows = []
for t in range(1, 41):
    Mt = Mt * M
    v = min(sp.multiplicity(2, e) for e in Mt if e != 0)
    rows.append((t, v))
print("  ", rows)
print("  最大的 v(t) - t/2 =", max(sp.Rational(v) - sp.Rational(t, 2) for t, v in rows))
