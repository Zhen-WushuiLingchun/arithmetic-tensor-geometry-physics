module

public import Mathlib.Analysis.PSeries
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! An entirely elementary enclosure for the four Dirichlet sums.
The first 32 terms are exact rationals. Both ends of the infinite
tail telescope, by Bernoulli's inequality in two directions. -/
@[expose] public noncomputable section
namespace ATGNotes.ZetaBox
open Filter Topology

def rem (p : ℕ) (x : ℝ) := 1 / ((p:ℝ) * x^p)
def term (p n : ℕ) : ℝ := 1 / ((n:ℝ)+1)^(p+1)
def value (p : ℕ) := ∑' n, term p n

theorem adjacent {p : ℕ} (hp : 0 < p) {x : ℝ} (hx : 0 < x) :
    1/(x+1)^(p+1) ≤ rem p x - rem p (x+1) ∧
    rem p x - rem p (x+1) ≤ 1/x^(p+1) := by
  have hxp : 0 < x+1 := by positivity
  have hpr : 0 < (p:ℝ) := by exact_mod_cast hp
  have h : (p:ℝ)/(x+1) ≤ p/x :=
    div_le_div_of_nonneg_left hpr.le hx (by linarith)
  have ht : 1 + (p:ℝ)/(x+1) ≤ (x+1)^p/x^p := by
    rw [← div_pow, show (x+1)/x = 1+1/x by field_simp]
    exact (add_le_add_right h 1).trans (by
      simpa only [mul_one_div] using one_add_mul_le_pow (a := 1/x) (by
        have : 0 ≤ 1/x := by positivity
        linarith) p)
  have hu : 1 - (p:ℝ)/x ≤ x^p/(x+1)^p := by
    rw [← div_pow, show x/(x+1) = 1+ -(1/(x+1)) by field_simp; ring]
    refine (sub_le_sub_left h 1).trans ?_
    simpa only [mul_neg, mul_one_div, sub_eq_add_neg] using
      one_add_mul_le_pow (a := -(1/(x+1))) (by
        have : 1/(x+1) ≤ 1 := (div_le_one hxp).mpr (by linarith)
        linarith) p
  unfold rem
  constructor
  · rw [pow_succ]; field_simp at ht ⊢; linarith
  · rw [pow_succ]; field_simp at hu ⊢; linarith

theorem rem_limit {p : ℕ} (hp : 0 < p) (a : ℝ) :
    Tendsto (fun n : ℕ => rem p (n+a)) atTop (𝓝 0) := by
  have hx := tendsto_atTop_add_const_right atTop a tendsto_natCast_atTop_atTop
  have h := ((Filter.tendsto_pow_atTop hp.ne').comp hx).inv_tendsto_atTop
  simpa [rem, one_div, mul_inv_rev, Function.comp_def] using h.mul_const (p:ℝ)⁻¹

theorem bracket {p N : ℕ} (hp : 0 < p) (hN : 0 < N) :
    let q := ∑ i ∈ Finset.range N, term p i
    q + rem p (N+1) ≤ value p ∧ value p ≤ q + rem p N := by
  have sm : Summable (term p) := by
    unfold term
    simpa only [Nat.cast_add, Nat.cast_one] using (summable_nat_add_iff 1).mpr
      (Real.summable_one_div_nat_pow (p := p+1) |>.mpr (by omega))
  have s := (summable_nat_add_iff N).mpr sm
  let f := fun n : ℕ => term p (n+N)
  have bound (a : ℝ) :
      Tendsto (fun n : ℕ => ∑ j ∈ Finset.range n,
        (rem p (j+a) - rem p (↑(j+1)+a))) atTop (𝓝 (rem p a)) := by
    simp_rw [Finset.sum_range_sub' (fun j : ℕ => rem p (j+a))]
    simpa using (tendsto_const_nhds (x := rem p a)).sub (rem_limit hp a)
  have lower : rem p (N+1) ≤ ∑' n, f n := by
    refine le_of_tendsto_of_tendsto' (bound (N+1)) s.hasSum.tendsto_sum_nat (fun n => ?_)
    refine Finset.sum_le_sum (fun i _ => ?_)
    simp only [term, Nat.cast_add, Nat.cast_one, add_left_comm, add_assoc, add_comm]
    convert (adjacent hp (x := (i:ℝ)+N+1) (by positivity)).2 using 1 <;> ring_nf
  have upper : (∑' n, f n) ≤ rem p N := by
    refine le_of_tendsto_of_tendsto' s.hasSum.tendsto_sum_nat (bound N) (fun n => ?_)
    refine Finset.sum_le_sum (fun i _ => ?_)
    simp only [term, Nat.cast_add, Nat.cast_one, add_assoc, add_comm]
    convert (adjacent hp (x := (i:ℝ)+N) (by positivity)).1 using 1 <;> ring_nf
  unfold value
  rw [← sm.sum_add_tsum_nat_add N]
  exact ⟨add_le_add_right lower _, add_le_add_right upper _⟩

set_option maxHeartbeats 900000 in
theorem s3 : 1.202042 < value 2 ∧ value 2 < 1.202072 := by
  have ht := bracket (p := 2) (N := 32) (by decide) (by decide)
  norm_num [Finset.sum_range_succ, term, rem] at ht
  constructor <;> linarith

set_option maxHeartbeats 900000 in
theorem s5 : 1.03692774 < value 4 ∧ value 4 < 1.03692777 := by
  have ht := bracket (p := 4) (N := 32) (by decide) (by decide)
  norm_num [Finset.sum_range_succ, term, rem] at ht
  constructor <;> linarith

set_option maxHeartbeats 900000 in
theorem s7 : 1.0083492773 < value 6 ∧ value 6 < 1.0083492774 := by
  have ht := bracket (p := 6) (N := 32) (by decide) (by decide)
  norm_num [Finset.sum_range_succ, term, rem] at ht
  constructor <;> linarith

set_option maxHeartbeats 900000 in
theorem s9 : 1.00200839282 < value 8 ∧ value 8 < 1.00200839283 := by
  have ht := bracket (p := 8) (N := 32) (by decide) (by decide)
  norm_num [Finset.sum_range_succ, term, rem] at ht
  constructor <;> linarith

end ATGNotes.ZetaBox
