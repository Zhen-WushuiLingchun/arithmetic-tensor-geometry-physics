/-
深度会话的草稿核查（不属于讲义的 Lean 库，不被 lake 构建）。

弦谱矩问题的两个有限情形。

1. 推论 ② 的下界第一次超出 Hankel 界的地方：两条线，位置之比 q 是代数数，
   位置本身和两个权任意，不能同时匹配四个矩 ζ(3), ζ(5), ζ(7), ζ(9)。
   这一步用到的是四次的代数关系，线性无关不够。
   前提是上游 `algebraicIndependent_pi_oddZeta` 的陈述（这里写成假设）。

2. 推论 ① 的 Jacobian 在 N = 2、r = 1 时的行列式。
-/
import Mathlib

noncomputable section

namespace StringMomentFollowup

open MvPolynomial

local notation "ℚ̄" => algebraicClosure ℚ ℂ

/-- π, ζ(3), ζ(5), …。 -/
def zetaFamily : Option ℕ → ℂ
  | none => (Real.pi : ℂ)
  | some n => riemannZeta (2 * n + 3)

/-- 上游 `algebraicIndependent_pi_oddZeta` 的陈述。 -/
def OddZetaIndependence : Prop := AlgebraicIndependent ℚ̄ zetaFamily

/-- 相容条件：`(1+q)² (m₁m₃ − m₂²)(m₀m₂ − m₁²) − q (m₀m₃ − m₁m₂)²`。 -/
def relPoly (q : ℚ̄) : MvPolynomial (Option ℕ) ℚ̄ :=
  (1 + C q) ^ 2 * (X (some 1) * X (some 3) - X (some 2) ^ 2)
      * (X (some 0) * X (some 2) - X (some 1) ^ 2)
    - C q * (X (some 0) * X (some 3) - X (some 1) * X (some 2)) ^ 2

/-- 取值点 (m₀, m₁, m₂, m₃) = (1, 0, 0, 1)。 -/
def ptA : Option ℕ → ℚ̄ := fun i => if i = some 0 ∨ i = some 3 then 1 else 0

/-- 取值点 (m₀, m₁, m₂, m₃) = (1, 0, 1, 0)。 -/
def ptB : Option ℕ → ℚ̄ := fun i => if i = some 0 ∨ i = some 2 then 1 else 0

/-- 对每个 q，相容条件都不是零多项式。 -/
theorem relPoly_ne_zero (q : ℚ̄) : relPoly q ≠ 0 := by
  intro h0
  have hA := congrArg (MvPolynomial.eval ptA) h0
  have hB := congrArg (MvPolynomial.eval ptB) h0
  simp [relPoly, ptA] at hA
  subst hA
  simp [relPoly, ptB] at hB

/-- 两条线、位置之比为代数数，不能精确匹配前四个矩。位置 `x` 和权 `w₁ w₂` 任意。 -/
theorem no_two_lines_algebraic_ratio (h : OddZetaIndependence) (q : ℚ̄) (x w₁ w₂ : ℂ)
    (h0 : w₁ + w₂ = riemannZeta 3)
    (h1 : x * (w₁ + (q : ℂ) * w₂) = riemannZeta 5)
    (h2 : x ^ 2 * (w₁ + (q : ℂ) ^ 2 * w₂) = riemannZeta 7)
    (h3 : x ^ 3 * (w₁ + (q : ℂ) ^ 3 * w₂) = riemannZeta 9) : False := by
  have e0 : zetaFamily (some 0) = riemannZeta 3 := by simp [zetaFamily]
  have e1 : zetaFamily (some 1) = riemannZeta 5 := by
    simp only [zetaFamily]; norm_num
  have e2 : zetaFamily (some 2) = riemannZeta 7 := by
    simp only [zetaFamily]; norm_num
  have e3 : zetaFamily (some 3) = riemannZeta 9 := by
    simp only [zetaFamily]; norm_num
  have hq : algebraMap ℚ̄ ℂ q = (q : ℂ) := rfl
  have hP : aeval zetaFamily (relPoly q) = 0 := by
    simp only [relPoly, map_sub, map_mul, map_pow, map_add, map_one, aeval_X, aeval_C,
      e0, e1, e2, e3, hq]
    rw [← h0, ← h1, ← h2, ← h3]
    ring
  exact relPoly_ne_zero q (h (by rw [hP, map_zero]))

/-- 推论 ① 的 Jacobian（N = 2 条线，其中 r = 1 条位置自由，d = 3 个矩）：
列是 `v(a)`、`v(x)`、`w·v'(x)`，行列式是 `w (x − a)²`。 -/
theorem confluent_det_three (a x w : ℝ) :
    Matrix.det !![1, 1, 0; a, x, w; a ^ 2, x ^ 2, 2 * w * x] = w * (x - a) ^ 2 := by
  rw [Matrix.det_fin_three]
  simp
  ring

end StringMomentFollowup

end

#print axioms StringMomentFollowup.no_two_lines_algebraic_ratio
#print axioms StringMomentFollowup.confluent_det_three
