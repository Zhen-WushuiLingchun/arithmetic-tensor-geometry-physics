module

public import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
public import Mathlib.Analysis.SpecialFunctions.Sqrt
public import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Chapter 8. The formula obtained by Gaussian angular integration.
The formal part starts at the elementary expression. Bounds follow by
the mean value theorem and do not use a Taylor approximation axiom. -/
@[expose] public noncomputable section
namespace ATGNotes.Lift
open Real

def w (x : ℝ) := √(x^2+2)
def slope (x : ℝ) := x / w x
def raw (x : ℝ) := w x * arctan (slope x) - arctan x
def excess (x : ℝ) := 8/π * raw x

theorem wpos (x : ℝ) : 0 < w x := by unfold w; positivity
theorem wsq (x : ℝ) : w x ^ 2 = x^2+2 := Real.sq_sqrt (by positivity)

theorem dw (x : ℝ) : HasDerivAt w (x/w x) x := by
  have h := (((hasDerivAt_id' x).fun_pow 2).add_const 2).sqrt (by dsimp; positivity)
  convert h using 1
  · rfl
  unfold w
  norm_num
  ring

theorem ds (x : ℝ) : HasDerivAt slope (2/(w x)^3) x := by
  have h := (hasDerivAt_id' x).fun_div (dw x) (wpos x).ne'
  convert h using 1
  · rfl
  have hp := wpos x
  field_simp
  nlinarith [wsq x]

theorem cancel (x : ℝ) :
    w x * (1/(1 + slope x ^ 2) * (2/w x^3)) = 1/(1+x^2) := by
  have hp := wpos x
  unfold slope
  field_simp
  nlinarith [wsq x]

theorem draw (x : ℝ) :
    HasDerivAt raw (slope x * arctan (slope x)) x := by
  have ht := (dw x).mul (ds x).arctan
  convert ht.sub (Real.hasDerivAt_arctan x) using 1
  · rfl
  rw [cancel]
  unfold slope
  ring

theorem dexcess (x : ℝ) :
    HasDerivAt excess (8/π*(slope x * arctan (slope x))) x :=
  (draw x).const_mul _

theorem one : excess 1 = 4*√3/3-2 := by
  have h : w 1 = √3 := by unfold w; norm_num
  unfold excess raw slope
  rw [h, one_div, arctan_inv_sqrt_three, arctan_one]
  have hp := Real.pi_pos
  field_simp
  ring

theorem atan_lower {r : ℝ} (hr : 0 ≤ r) : r / (1+r^2) ≤ arctan r := by
  have har := Real.arctan_nonneg.mpr hr
  have a := Real.sin_le (show 0 ≤ 2 * arctan r by positivity)
  rw [Real.sin_two_mul, Real.sin_arctan, Real.cos_arctan] at a
  have eq : 2 * (r / √(1+r^2)) * (1 / √(1+r^2)) = 2*(r/(1+r^2)) := by
    rw [mul_assoc, div_mul_div_comm, ← sq, Real.sq_sqrt (by positivity)]
    ring
  rw [eq] at a
  linarith

theorem slope_bounds {x : ℝ} (hx : 0 ≤ x) :
    (x^2-x^4)/2 ≤ slope x * arctan (slope x) ∧
    slope x * arctan (slope x) ≤ x^2/2 := by
  have hp := wpos x
  have hr : 0 ≤ slope x := by unfold slope; positivity
  constructor
  · refine le_trans ?_ (mul_le_mul_of_nonneg_left (atan_lower hr) hr)
    have eq : slope x * (slope x / (1+slope x^2)) = x^2/(2*(1+x^2)) := by
      rw [← mul_div_assoc, ← sq]
      unfold slope
      rw [div_pow, wsq]
      field_simp
      ring
    rw [eq]
    field_simp
    nlinarith [show 0 ≤ x^6 by positivity]
  · refine le_trans (mul_le_mul_of_nonneg_left (Real.arctan_le_self hr) hr) ?_
    rw [← sq]
    unfold slope
    rw [div_pow, wsq]
    field_simp
    nlinarith [sq_nonneg (x^2)]

theorem from_slope {f d : ℝ → ℝ} (hf : ∀ x, HasDerivAt f (d x) x)
    (hd : ∀ x : ℝ, 0 ≤ x → 0 ≤ d x) {x : ℝ} (hx : 0 ≤ x) : f 0 ≤ f x := by
  rcases eq_or_lt_of_le hx with he|he
  · exact le_of_eq (congrArg f he)
  have hc : Continuous f := continuous_iff_continuousAt.mpr fun t => (hf t).continuousAt
  obtain ⟨c, hc', hs⟩ := exists_hasDerivAt_eq_slope f d he hc.continuousOn (fun z _ => hf z)
  have hw := hd c hc'.1.le
  rw [hs] at hw
  have e := (le_div_iff₀ (sub_pos.mpr he)).mp hw
  rw [zero_mul] at e
  exact sub_nonneg.mp e

theorem cubic {x : ℝ} (hx : 0 ≤ x) :
    (1-3*x^2/5) * (4*x^3/(3*π)) ≤ excess x ∧ excess x ≤ 4*x^3/(3*π) := by
  have du (t : ℝ) : HasDerivAt (fun t : ℝ => t^3/6) (t^2/2) t := by
    convert ((hasDerivAt_id' t).fun_pow 3).div_const 6 using 1
    norm_num
    ring
  have dl (t : ℝ) : HasDerivAt (fun t : ℝ => t^3/6-t^5/10) ((t^2-t^4)/2) t := by
    convert (du t).sub (((hasDerivAt_id' t).fun_pow 5).div_const 10) using 1
    norm_num
    ring
  have hz : raw 0 = 0 := by simp [raw, slope]
  have h₁ := from_slope (fun t => (du t).sub (draw t))
    (fun t ht => sub_nonneg.mpr (slope_bounds ht).2) hx
  have h₂ := from_slope (fun t => (draw t).sub (dl t))
    (fun t ht => sub_nonneg.mpr (slope_bounds ht).1) hx
  simp only [Pi.sub_apply, hz, zero_pow, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
    zero_div, sub_zero] at h₁ h₂
  unfold excess
  have hp := Real.pi_pos
  constructor <;> field_simp <;> linarith

end ATGNotes.Lift
