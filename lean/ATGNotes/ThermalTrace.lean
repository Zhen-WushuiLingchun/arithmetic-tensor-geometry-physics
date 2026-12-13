module

public import Mathlib.NumberTheory.ZetaValues
public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
public import Mathlib.Analysis.Normed.Group.Tannery
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Exact high-temperature limit for the positive sum after exchanging the
two free-oscillator sums, and the variance identity for any finite spectrum. -/
@[expose] public noncomputable section
namespace ATGNotes.ThermalTrace
open Real Filter Topology Finset

def ratio (x : ℝ) := x/(exp x-1)
def term (β : ℝ) (m : ℕ) := 1/(m:ℝ)^2 * ratio (m*β)

theorem ratio_lim : Tendsto ratio (𝓝[>] (0:ℝ)) (𝓝 1) := by
  have h := (hasDerivAt_exp 0).tendsto_slope_zero_right.inv₀ (exp_pos 0).ne'
  change Tendsto (fun x => x/(exp x-1)) _ _
  simpa [smul_eq_mul,mul_inv_rev,div_eq_mul_inv,mul_comm] using h

theorem ratio_bound (x : ℝ) (h : 0 ≤ x) : 0 ≤ ratio x ∧ ratio x ≤ 1 := by
  rcases h.eq_or_lt with rfl|hp
  · simp [ratio]
  have ht := add_one_le_exp x
  have h0 : 0 < exp x-1 := by linarith
  exact ⟨div_nonneg hp.le h0.le,(div_le_iff₀ h0).mpr (by linarith)⟩

theorem high_temperature :
    Tendsto (fun β => ∑' m, term β m) (𝓝[>] (0:ℝ)) (𝓝 (π^2/6)) := by
  rw [← hasSum_zeta_two.tsum_eq]
  refine tendsto_tsum_of_dominated_convergence (f:=term) hasSum_zeta_two.summable ?_ ?_
  · intro m
    by_cases h : m = 0
    · simp [h,term]
    have hc : Tendsto (fun β : ℝ => (m:ℝ)*β) (𝓝[>] 0) (𝓝[>] 0) := by
      apply tendsto_nhdsWithin_iff.mpr
      constructor
      · simpa using ((tendsto_id.mono_left nhdsWithin_le_nhds).const_mul (m:ℝ) :
          Tendsto (fun β : ℝ => (m:ℝ)*β) (𝓝[>] 0) (𝓝 ((m:ℝ)*0)))
      · filter_upwards [self_mem_nhdsWithin] with β hβ
        change (0:ℝ) < β at hβ
        exact show 0 < (m:ℝ)*β by positivity
    simpa only [term,Function.comp_def,mul_one] using (ratio_lim.comp hc).const_mul (1/(m:ℝ)^2)
  · filter_upwards [self_mem_nhdsWithin] with β hb m
    change (0:ℝ) < β at hb
    obtain ⟨h₁,h₂⟩ := ratio_bound (↑m*β) (by positivity)
    unfold term
    rw [Real.norm_of_nonneg (mul_nonneg (by positivity) h₁)]
    exact mul_le_of_le_one_right (by positivity) h₂

theorem variance {ι : Type*} [Fintype ι] (p E : ι → ℝ)
    (hp : ∑ i, p i = 1) :
    ∑ i, ∑ j, p i*p j*(E i-E j)^2 =
    2*((∑ i, p i*E i^2) - (∑ i, p i*E i)^2) := by
  have step (i : ι) :
      ∑ j, p i*p j*(E i-E j)^2 =
      p i*E i^2 - 2*(p i*E i)*(∑ j, p j*E j) + p i*(∑ j, p j*E j^2) := by
    have h (j : ι) : p i*p j*(E i-E j)^2 =
        p i*E i^2*p j - 2*(p i*E i)*(p j*E j) + p i*(p j*E j^2) := by ring
    simp_rw [h, sum_add_distrib, sum_sub_distrib, ← mul_sum, hp, mul_one]
  simp_rw [step]
  rw [sum_add_distrib,sum_sub_distrib,← sum_mul,← mul_sum,← sum_mul,hp]
  ring

end ATGNotes.ThermalTrace
