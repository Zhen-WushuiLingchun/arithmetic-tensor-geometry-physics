module

public import Mathlib.MeasureTheory.Integral.Bochner.Set
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A strict two-row moment inequality on the half-line. Integrability of
both densities with both weights is required. No continuity hypotheses,
exchange of integrals or assertion about an ODE solution are needed. -/
@[expose] public noncomputable section
namespace ATGNotes.PositiveMoments
open MeasureTheory Filter Set

def mass (f : ℝ → ℝ) : ℝ := ∫ x in Ioi (0:ℝ), f x

theorem pos_above {f : ℝ → ℝ} (h : IntegrableOn f (Ioi (0:ℝ))) {a : ℝ}
    (ha : 0 ≤ a) (hn : ∀ x : ℝ, 0 < x → 0 ≤ f x)
    (hp : ∀ x : ℝ, a < x → 0 < f x) : 0 < mass f := by
  have e : 0 ≤ᵐ[volume.restrict (Ioi (0:ℝ))] f :=
    (ae_restrict_mem measurableSet_Ioi).mono fun x hx => hn x hx
  apply (setIntegral_pos_iff_support_of_nonneg_ae e h).mpr
  have sub : Ioi a ⊆ Function.support f ∩ Ioi (0:ℝ) :=
    fun x hx => ⟨(hp x hx).ne',ha.trans_lt hx⟩
  apply lt_of_lt_of_le _ (measure_mono sub)
  exact isOpen_Ioi.measure_pos _ (nonempty_Ioi)

theorem positive {f : ℝ → ℝ} (h : IntegrableOn f (Ioi (0:ℝ)))
    (hp : ∀ x : ℝ, 0 < x → 0 < f x) : 0 < mass f :=
  pos_above h le_rfl (fun x hx => (hp x hx).le) hp

def weight (k : ℕ) (f : ℝ → ℝ) (x : ℝ) := x^k*f x

/-- At c the two factors change sign together. -/
theorem crossing {f g : ℝ → ℝ} (pg : ∀ x : ℝ, 0 < x → 0 < g x)
    (ratio : StrictMonoOn (fun x => f x/g x) (Ioi 0)) {k : ℕ} (hk : k ≠ 0)
    {c : ℝ} (hc : 0 < c) {x : ℝ} (hx : 0 < x) (hne : x ≠ c) :
    0 < (x^k-c^k)*(f x-f c/g c*g x) := by
  rcases hne.lt_or_gt with h|h
  · have t : f x/g x < f c/g c := ratio hx hc h
    exact mul_pos_of_neg_of_neg (sub_neg.mpr (pow_lt_pow_left₀ h hx.le hk))
      (sub_neg.mpr ((div_lt_iff₀ (pg x hx)).mp t))
  · have t : f c/g c < f x/g x := ratio hc hx h
    exact mul_pos (sub_pos.mpr (pow_lt_pow_left₀ h hc.le hk))
      (sub_pos.mpr ((lt_div_iff₀ (pg x hx)).mp t))

theorem weighted {f g : ℝ → ℝ} {k : ℕ} (hk : k ≠ 0)
    (hf : IntegrableOn f (Ioi (0:ℝ))) (hg : IntegrableOn g (Ioi (0:ℝ)))
    (hf' : IntegrableOn (weight k f) (Ioi (0:ℝ)))
    (hg' : IntegrableOn (weight k g) (Ioi (0:ℝ)))
    (pg : ∀ x : ℝ, 0 < x → 0 < g x)
    (ratio : StrictMonoOn (fun x => f x / g x) (Ioi 0)) :
    mass f * mass (weight k g) < mass (weight k f) * mass g := by
  have b := positive hg pg
  have b' := positive hg' fun x hx => mul_pos (pow_pos hx _) (pg x hx)
  let c := (mass (weight k g)/mass g) ^ ((k:ℝ)⁻¹)
  have hc : 0 < c := Real.rpow_pos_of_pos (div_pos b' b) _
  have ec : c^k = mass (weight k g)/mass g :=
    Real.rpow_inv_natCast_pow (div_pos b' b).le hk
  let d := f c/g c
  let F (x : ℝ) := weight k f x - c^k*f x - d*(weight k g x - c^k*g x)
  have e (x : ℝ) : F x=(x^k-c^k)*(f x-f c/g c*g x) := by
    unfold F weight d
    ring
  have hp (x : ℝ) (hx : 0 < x) (hne : x ≠ c) : 0 < F x := by
    rw [e]
    exact crossing pg ratio hk hc hx hne
  have i₁ := Integrable.sub' hf' (Integrable.const_mul hf (c^k))
  have i₂ := Integrable.sub' hg' (Integrable.const_mul hg (c^k))
  have ip : IntegrableOn F (Ioi (0:ℝ)) := i₁.sub (i₂.const_mul d)
  have pos : 0 < mass F := by
    apply pos_above ip hc.le _ (fun x hx => hp x (hc.trans hx) hx.ne')
    intro x hx
    by_cases h : x=c
    · simp [e,h]
    · exact (hp x hx h).le
  have value : mass F = mass (weight k f) - c^k*mass f -
      d*(mass (weight k g) - c^k*mass g) := by
    unfold mass F
    rw [integral_sub i₁ (i₂.const_mul d), integral_const_mul,
      integral_sub hf' (Integrable.const_mul hf _), integral_const_mul,
      integral_sub hg' (Integrable.const_mul hg _), integral_const_mul]
  rw [value,ec,div_mul_cancel₀ _ b.ne',sub_self,mul_zero,sub_zero,sub_pos] at pos
  rw [div_mul_eq_mul_div,div_lt_iff₀ b] at pos
  rwa [mul_comm (mass f)]

theorem strict {f g : ℝ → ℝ} {r s : ℕ} (hrs : r < s)
    (hf : IntegrableOn (weight r f) (Ioi (0:ℝ)))
    (hg : IntegrableOn (weight r g) (Ioi (0:ℝ)))
    (hf' : IntegrableOn (weight s f) (Ioi (0:ℝ)))
    (hg' : IntegrableOn (weight s g) (Ioi (0:ℝ)))
    (pg : ∀ x : ℝ, 0 < x → 0 < g x)
    (ratio : StrictMonoOn (fun x => f x/g x) (Ioi 0)) :
    mass (weight r f) * mass (weight s g) < mass (weight s f) * mass (weight r g) := by
  have e (h : ℝ → ℝ) : weight (s-r) (weight r h) = weight s h := by
    ext x
    unfold weight
    rw [← mul_assoc,← pow_add,Nat.sub_add_cancel hrs.le]
  rw [← e f,← e g]
  apply weighted (Nat.sub_pos_of_lt hrs).ne' hf hg (by rwa [e]) (by rwa [e])
    (fun x hx => mul_pos (pow_pos hx _) (pg x hx))
  intro x hx y hy hxy
  change 0 < x at hx
  change 0 < y at hy
  simp only [weight, mul_div_mul_left _ _ (pow_pos hx r).ne',
    mul_div_mul_left _ _ (pow_pos hy r).ne']
  exact ratio hx hy hxy

end ATGNotes.PositiveMoments
