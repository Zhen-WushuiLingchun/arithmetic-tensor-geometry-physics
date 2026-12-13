module

public import ATGNotes.LocalPlaces
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! Local prices after reducing a matrix to its positive singular values, and
a proof of the analytic step in the stronger product estimate. -/
@[expose] public noncomputable section
namespace ATGNotes.Renyi
open Real Finset

variable {ι : Type} [Fintype ι] [Nonempty ι]

/-- Moving from unnormalized singular values to probabilities does not
lose the normalization term. F is the Frobenius norm. -/
theorem normalized (σ : ι → ℝ) (hσ : ∀ i, 0 < σ i)
    (F w d l α : ℝ) (hF : 0 < F) (hw : 0 < w)
    (ha : α = l/(2*w)) (hd : d = w*(1-α)) (ha' : α < 1) :
    w * log (∑ i, (σ i)^(l/w)) =
    l * log F + d * (log (∑ i, ((σ i / F)^2)^α) / (1-α)) := by
  have hex : 2 * α = l / w := by rw [ha]; field_simp
  have hstep (i : ι) : ((σ i / F)^2)^α =
      (σ i)^(l/w) * (F^(l/w))⁻¹ := by
    rw [← Real.rpow_two, ← Real.rpow_mul (by exact div_nonneg (hσ i).le hF.le),
      hex, Real.div_rpow (hσ i).le hF.le, div_eq_mul_inv]
  have hs : 0 < ∑ i, (σ i)^(l/w) :=
    sum_pos (fun i _ => Real.rpow_pos_of_pos (hσ i) _) univ_nonempty
  have hf := Real.rpow_pos_of_pos hF (l/w)
  simp_rw [hstep]
  rw [← sum_mul, ← div_eq_mul_inv, Real.log_div hs.ne' hf.ne', Real.log_rpow hF, hd]
  have hne : 1 - α ≠ 0 := sub_ne_zero.mpr ha'.ne'
  field_simp
  ring

def price (w : ℝ) (a : ι → ℝ) := w * log (∑ i, exp (a i/w))

theorem uniform (w : ℝ) (hw : 0 < w) (a : ι → ℝ) :
    w * log (Fintype.card ι) + (∑ i, a i) / Fintype.card ι ≤ price w a := by
  let n : ℝ := Fintype.card ι
  have hn : 0 < n := Nat.cast_pos.mpr Fintype.card_pos
  let Z := ∑ i, exp (a i/w)
  have hz : 0 < Z := sum_pos (fun _ _ => Real.exp_pos _) univ_nonempty
  have h (i : ι) :
      log n + a i * w⁻¹ - log Z ≤ n * exp (a i/w) * Z⁻¹ - 1 := by
    have he := Real.exp_pos (a i/w)
    have q := Real.log_le_sub_one_of_pos (div_pos (mul_pos hn he) hz)
    rw [Real.log_div (mul_pos hn he).ne' hz.ne', Real.log_mul hn.ne' he.ne',
      Real.log_exp, div_eq_mul_inv, div_eq_mul_inv (n * _)] at q
    exact q
  have hsum := Finset.sum_le_sum (s := univ) (fun i _ => h i)
  simp only [sum_sub_distrib, sum_add_distrib, sum_const, card_univ,
    nsmul_eq_mul, ← sum_mul, ← mul_sum, mul_one] at hsum
  change n * log n + (∑ i, a i) * w⁻¹ - n * log Z ≤ n * Z * Z⁻¹ - n at hsum
  rw [mul_assoc, mul_inv_cancel₀ hz.ne', mul_one, sub_self] at hsum
  change w * log n + (∑ i, a i) / n ≤ w * log Z
  rw [← le_sub_iff_add_le', div_le_iff₀ hn]
  field_simp at hsum
  linarith

/-- Applied with a_i = λ log σ_i and b_{p,i} = -λ e_{p,i} log p.
The total inequality is the contribution of the maximal nonzero minor. -/
theorem matrix_product {P : Type} [Fintype P] (d l : ℝ) (hd : 0 < d) (hl : 0 < l)
    (a : ι → ℝ) (b : P → ι → ℝ)
    (minor : 0 ≤ (∑ i, a i) + ∑ p, ∑ i, b p i) :
    l / 2 * log (Fintype.card ι) ≤
      price (d+l/2) a - d * log (Fintype.card ι) +
      ∑ p, (price d (b p) - d * log (Fintype.card ι)) := by
  have h₀ := uniform _ (by positivity : 0 < d+l/2) a
  have h₁ := Finset.sum_le_sum (s := univ) (fun p _ =>
    show (∑ i, b p i) * (Fintype.card ι : ℝ)⁻¹ ≤ price d (b p) - d * log (Fintype.card ι) by
      rw [← div_eq_mul_inv, le_sub_iff_add_le', add_comm]
      linarith [uniform d hd (b p)])
  rw [← sum_mul] at h₁
  have h₂ := mul_nonneg minor (by positivity : 0 ≤ (Fintype.card ι : ℝ)⁻¹)
  rw [div_eq_mul_inv (∑ i, a i)] at h₀
  linarith

theorem filter (x : ℝ) (hx : 0 < x) :
    (x⁻¹)^2 / 2 + 1 / 2 = (1 + (x^2)⁻¹) / 2 ∧
    (1 / (1 + x^2)) / (x^2/(1+x^2)) = (x^2)⁻¹ ∧
    1 / (1 + x^2) + x^2 / (1 + x^2) = 1 := by
  refine ⟨?_, ?_, ?_⟩ <;> field_simp
  ring

theorem temperature (p : ℝ) (hp : 0 < p) (m : ℕ) :
    exp (-(2*m * log p)) = ((p^m)^2)⁻¹ := by
  rw [mul_assoc, Real.exp_neg, two_mul, Real.exp_add, Real.exp_nat_mul,
    Real.exp_log hp, pow_two]

theorem hadamard_bound :
    log 2 + log (2/4) + log (2/(1+1/4)) = log (8/5) ∧
    0 < log (8/5) ∧ log (8/5) < log 2 := by
  rw [← Real.log_mul (by norm_num : (2:ℝ) ≠ 0) (by norm_num : (2:ℝ)/4 ≠ 0),
    show (2:ℝ)*(2/4)=1 from by norm_num, Real.log_one, zero_add,
    show (2:ℝ)/(1+1/4)=8/5 from by norm_num]
  exact ⟨rfl, Real.log_pos (by norm_num), Real.log_lt_log (by norm_num) (by norm_num)⟩

end ATGNotes.Renyi
