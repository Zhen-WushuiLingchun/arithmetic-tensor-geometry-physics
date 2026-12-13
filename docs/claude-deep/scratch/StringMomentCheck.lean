/-
深度会话的草稿核查（不属于讲义的 Lean 库，不被 lake 构建）。

弦谱矩逆问题里最小的一个情形：一条位置为代数数的共振线不能同时匹配前两个矩。
即：不存在代数数 x 和复数 w 使 w = ζ(3) 且 w·x = ζ(5)。
前提是上游 `algebraicIndependent_pi_oddZeta` 的陈述（这里写成假设 `OddZetaIndependence`）。
-/
import Mathlib

noncomputable section

namespace StringMomentCheck

open MvPolynomial

local notation "ℚ̄" => algebraicClosure ℚ ℂ

/-- π, ζ(3), ζ(5), …。 -/
def zetaFamily : Option ℕ → ℂ
  | none => (Real.pi : ℂ)
  | some n => riemannZeta (2 * n + 3)

/-- 上游 `algebraicIndependent_pi_oddZeta` 的陈述。 -/
def OddZetaIndependence : Prop := AlgebraicIndependent ℚ̄ zetaFamily

/-- ζ(5) 不是 ζ(3) 的代数倍数。 -/
theorem zeta5_ne_alg_mul_zeta3 (h : OddZetaIndependence) (x : ℚ̄) :
    riemannZeta 5 ≠ (x : ℂ) * riemannZeta 3 := by
  intro heq
  have h3 : zetaFamily (some 0) = riemannZeta 3 := by simp [zetaFamily]
  have h5 : zetaFamily (some 1) = riemannZeta 5 := by
    simp only [zetaFamily]; norm_num
  have hp : aeval zetaFamily
      (X (some 1) - C x * X (some 0) : MvPolynomial (Option ℕ) ℚ̄) = 0 := by
    rw [map_sub, map_mul, aeval_X, aeval_X, aeval_C, h3, h5, heq]
    exact sub_self _
  have h0 : (X (some 1) - C x * X (some 0) : MvPolynomial (Option ℕ) ℚ̄) = 0 :=
    h (by rw [hp, map_zero])
  have h1 := congrArg
    (fun p : MvPolynomial (Option ℕ) ℚ̄ => p.coeff (Finsupp.single (some 1) 1)) h0
  simp [MvPolynomial.coeff_C_mul, MvPolynomial.coeff_X', Finsupp.single_eq_single_iff] at h1

/-- 一条代数位置的共振线不能精确匹配前两个矩 m₀ = ζ(3)、m₁ = ζ(5)。权 `w` 任意。 -/
theorem no_single_algebraic_line (h : OddZetaIndependence) (x : ℚ̄) (w : ℂ) :
    ¬ (w = riemannZeta 3 ∧ w * (x : ℂ) = riemannZeta 5) := by
  rintro ⟨hw, hx⟩
  apply zeta5_ne_alg_mul_zeta3 h x
  rw [← hx, hw, mul_comm]

end StringMomentCheck

end

#print axioms StringMomentCheck.no_single_algebraic_line
