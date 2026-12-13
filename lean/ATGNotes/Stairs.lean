module

public import ATGNotes.Relay
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination

/-! The single crossed slice. The algebraic multiplicity input and Schur
triangularization are separate. This file checks the counting and norm steps. -/
@[expose] public noncomputable section
namespace ATGNotes.Stairs
open Finset

/-- Reciprocal, distinct eigenvalues with multiplicities u,v. Cost uses
their absolute values r and r⁻¹. Counted twice to avoid fractions. -/
theorem reciprocal (u v r : ℝ) (hu : 1 ≤ u) (hv : 1 ≤ v) (hr : 0 < r) :
    let x := u*r + v/r
    2 ≤ x ∧ 2*u*v ≤ x*(x-1) := by
  have h : 1 ≤ u*v := by nlinarith
  have e : (u*r + v/r)^2 - 4*u*v = (u*r - v/r)^2 := by field_simp; ring
  have hp : 0 ≤ u*r+v/r :=
    add_nonneg (mul_nonneg (by linarith) hr.le) (div_nonneg (by linarith) hr.le)
  have hq := sq_nonneg (u*r-v/r)
  have hx : 2 ≤ u*r+v/r := by nlinarith
  exact ⟨hx,by nlinarith⟩

/-- The -1 group and the reciprocal pairs are aggregated without rounding. -/
theorem groups {ι : Type} (s : Finset ι) (weight count : ι → ℝ)
    (nonneg : ∀ i, 0 ≤ weight i)
    (bound : ∀ i, 2*count i ≤ weight i * (weight i - 1)) :
    2*(∑ i ∈ s, count i) ≤ (∑ i ∈ s, weight i) * ((∑ i ∈ s, weight i)-1) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [sum_insert hi, sum_insert hi]
    have hp := mul_nonneg (nonneg i) (sum_nonneg (s := s) (fun j _ => nonneg j))
    nlinarith [bound i]

/-- s is the next triangular threshold above s*(s-1)/2.
k is an integer count, so k < s implies k+1 ≤ s. -/
theorem threshold (s k h b A : ℝ) (hk : 0 ≤ k)
    (step : k < s → k+1 ≤ s) (ht : s*(s-1) < 2*h)
    (hm : 2*h ≤ k*(k+1) + b*(b-1))
    (hb : 0 ≤ b) (hw : k+b ≤ A) : s ≤ A := by
  by_contra! hn
  have he : k+1 ≤ s := step (by linarith)
  have ht' : b*(b-1) ≤ (s-k)*(s-k-1) := by
    nlinarith [mul_nonneg (show 0 ≤ s-k-b by linarith) (show 0 ≤ s-k+b-1 by linarith)]
  nlinarith [mul_nonneg hk (show 0 ≤ s-k-1 by linarith)]

/-- If y=‖W‖, c=Re tr W, x=‖I-W‖ and the spectral estimate gives
s≤y and c≤y, the norm denominator has the claimed lower bound. -/
theorem norm_sum (D s x y c : ℝ) (hs : 1 ≤ s) (hx : 0 ≤ x)
    (h : x^2 = D + y^2 - 2*c) (hc : c ≤ y) (hy : s ≤ y) :
    s + Real.sqrt (D+s^2-2*s) ≤ x+y := by
  have he : Real.sqrt (D+s^2-2*s) ≤ x :=
    (Real.sqrt_le_iff).mpr ⟨hx, by nlinarith⟩
  linarith

/-- The maximum coefficient for a fixed nonzero pair of Frobenius
norms. For complex preparations this applies to amplitude moduli. -/
theorem coefficient_upper (x y a b u v c : ℝ)
    (ha : a^2+b^2=1) (hv : u^2+v^2=1)
    (h₁ : c*x=a*u) (h₂ : c*y=b*v) :
    c^2*(x+y)^2 ≤ 1 := by
  rw [← mul_pow, mul_add, h₁,h₂]
  have e : (a^2+b^2)*(u^2+v^2)=1 := by rw [ha,hv,one_mul]
  nlinarith [sq_nonneg (a*v-b*u)]

theorem coefficient_attain (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (h : 0 < x+y) :
    ∃ a b : ℝ, a^2+b^2=1 ∧ (x+y)⁻¹*x=a*a ∧ (x+y)⁻¹*y=b*b := by
  refine ⟨Real.sqrt (x/(x+y)), Real.sqrt (y/(x+y)), ?_, ?_, ?_⟩
  · rw [Real.sq_sqrt (div_nonneg hx h.le), Real.sq_sqrt (div_nonneg hy h.le),
      ← add_div, div_self h.ne']
  · rw [← sq, Real.sq_sqrt (div_nonneg hx h.le), div_eq_mul_inv, mul_comm]
  · rw [← sq, Real.sq_sqrt (div_nonneg hy h.le), div_eq_mul_inv, mul_comm]

theorem qutrit_plateau :
    {r : Fin 10 | 3 ≤ r.val ∧ r.val ≤ 5} =
    {r : Fin 10 | 2*3 < 2*(9-r.val) ∧ 2*(9-r.val) ≤ 3*4} := by
  ext i
  simp only [Set.mem_ofPred_eq]
  omega

end ATGNotes.Stairs
