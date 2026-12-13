module

public import ATGNotes.Geometry
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Algebraic and metric parts of the two-relay argument. The final step
uses the price and correlation bounds explicitly as hypotheses. -/
@[expose] public noncomputable section
namespace ATGNotes.Relay

theorem line_bound (s x : ℝ) (h : 0 ≤ 1-2*s*x+s^2) :
    Real.sqrt (1-2*s*x+s^2) ≤ 1-s*x+s^2/2 := by
  apply (Real.sqrt_le_iff).2
  constructor
  · linarith
  · nlinarith [sq_nonneg (s*x-s^2/2)]

theorem quadratic_saving (t u r k x y : ℝ) (ht : 0 < t) (hu : 0 < u)
    (hx : x ≤ 1) (hy : y ≤ 1) (hk : k=t*x+u*y) (hr : r < k) :
    let s := (k-r)/(t+u)
    2*(t*Real.sqrt (1-2*s*x+s^2)+u*Real.sqrt (1-2*s*y+s^2)+r*s)
      ≤ 2*(t+u) - (k-r)^2/(t+u) := by
  let s := (k-r)/(t+u)
  have hs : 0 < s := div_pos (sub_pos.mpr hr) (by positivity)
  have h1 := mul_le_mul_of_nonneg_left (line_bound s x (by nlinarith [sq_nonneg (s-1)])) ht.le
  have h2 := mul_le_mul_of_nonneg_left (line_bound s y (by nlinarith [sq_nonneg (s-1)])) hu.le
  have eq : 2*(t*(1-s*x+s^2/2)+u*(1-s*y+s^2/2)+r*s) =
      2*(t+u) - (k-r)^2/(t+u) := by
    dsimp [s]
    rw [hk]
    field_simp
    ring
  dsimp only
  rw [← eq]
  exact mul_le_mul_of_nonneg_left (add_le_add_left (add_le_add h1 h2) _) (by norm_num)

theorem angles (t u a b : ℝ) (ht : 0 < t) (hu : 0 < u)
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (∃ c : ℝ, -1 < c ∧ c < 1 ∧ a^2 < t^2+u^2+2*t*u*c ∧
      b^2 < t^2+u^2-2*t*u*c) ↔
    max a b < t+u ∧ a^2+b^2 < 2*(t^2+u^2) := by
  have hw : 0 < 2*t*u := by positivity
  constructor
  · rintro ⟨c,hc,hc',h₁,h₂⟩
    have low := mul_lt_mul_of_pos_left hc hw
    have high := mul_lt_mul_of_pos_left hc' hw
    refine ⟨max_lt ?_ ?_, by linarith⟩
    · nlinarith
    · nlinarith
  · rintro ⟨hab,h⟩
    obtain ⟨a₁,b₁⟩ := max_lt_iff.mp hab
    let l := (a^2-(t^2+u^2))/(2*t*u)
    let v := (t^2+u^2-b^2)/(2*t*u)
    have hl : l < 1 := (div_lt_iff₀ hw).mpr (by nlinarith)
    have hv : -1 < v := (lt_div_iff₀ hw).mpr (by nlinarith)
    have hlv : l < v := (div_lt_div_iff_of_pos_right hw).mpr (by linarith)
    have gap : max (-1) l < min 1 v :=
      lt_min (max_lt (by norm_num) hl) (max_lt hv hlv)
    obtain ⟨c,hc,hc'⟩ := exists_between gap
    obtain ⟨lo,lc⟩ := max_lt_iff.mp hc
    obtain ⟨hi,cv⟩ := lt_min_iff.mp hc'
    refine ⟨c,lo,hi,?_,?_⟩
    · linarith [(div_lt_iff₀ hw).mp lc]
    · linarith [(lt_div_iff₀ hw).mp cv]

theorem shifted (t u a b : ℝ) (ht : 0 < t) (hu : 0 < u)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (h : max a b < t+u)
    (hout : 2*(t^2+u^2) ≤ a^2+b^2) :
    ∃ ξ : ℝ, -(t^2+u^2) < ξ ∧ ξ < t^2+u^2 ∧
      Real.sqrt (t^2+u^2+ξ) ≤ a ∧ Real.sqrt (t^2+u^2-ξ) ≤ b := by
  obtain ⟨h₁,h₂⟩ := max_lt_iff.mp h
  refine ⟨t^2+u^2-b^2, ?_, ?_, ?_, ?_⟩
  · nlinarith [sq_nonneg (t-u)]
  · nlinarith [sq_nonneg (t-u)]
  · exact (Real.sqrt_le_iff).mpr ⟨ha, by linarith⟩
  · exact (Real.sqrt_le_iff).mpr ⟨hb, by linarith⟩

/-- Scaled coordinates. Multiplying both tables and the width by √5
eliminates all radicals from the positions. -/
theorem unequal_rays :
    Real.sqrt ((2-2/3)^2+1^2) = 5/3 ∧
    Real.sqrt (2^2+(1-5/12)^2) = 25/12 ∧
    2*(5/3:ℝ)+(8/5)*(2/3)=22/5 ∧
    2*(25/12:ℝ)+(14/25)*(5/12)=22/5 := by
  refine ⟨(Real.sqrt_eq_iff_mul_self_eq_of_pos (by norm_num)).mpr ?_,
    (Real.sqrt_eq_iff_mul_self_eq_of_pos (by norm_num)).mpr ?_, ?_, ?_⟩ <;> norm_num

theorem exponent : (4*Real.sqrt 5-2*(22/5))/6 = (10*Real.sqrt 5-22)/15 ∧
    5 < 225*((10*Real.sqrt 5-22)/15) := by
  refine ⟨by ring,?_⟩
  have hs := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)
  nlinarith [Real.sqrt_nonneg 5]

/-- P and W are normalized by the same half-perimeter. A and B
are the corresponding normalized branch prices, g and h their deficits. -/
theorem combine (F P A B W g h : ℝ)
    (corr : F ≤ (2:ℝ)^(P-W))
    (total : (2:ℝ)^P ≤ 2^A + 2^B)
    (first : A ≤ W-g) (second : B ≤ W-h) :
    F ≤ (2:ℝ)^(-g) + 2^(-h) := by
  have H (x y : ℝ) (e : x ≤ W-y) : (2:ℝ)^(x-W) ≤ 2^(-y) :=
    Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
  apply corr.trans
  apply le_trans _ (add_le_add (H A g first) (H B h second))
  rw [Real.rpow_sub (by norm_num : (0:ℝ) < 2),
      Real.rpow_sub (by norm_num : (0:ℝ) < 2),
      Real.rpow_sub (by norm_num : (0:ℝ) < 2), ← add_div]
  exact div_le_div_of_nonneg_right total (by positivity)

theorem fidelity_225 :
    (2:ℝ)^(1-225*((10*Real.sqrt 5-22)/15)) < (48/1000:ℝ) := by
  apply lt_of_pow_lt_pow_left₀ 5 (by norm_num)
  rw [← Real.rpow_mul_natCast (by norm_num : (0:ℝ) ≤ 2)]
  apply lt_trans (b := (2:ℝ)^(-(22:ℝ)))
  · apply Real.rpow_lt_rpow_of_exponent_lt (by norm_num)
    push_cast
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5), Real.sqrt_nonneg 5]
  · rw [Real.rpow_neg (by norm_num : (0:ℝ) ≤ 2),
      show (22:ℝ) = ((22:ℕ):ℝ) by norm_num, Real.rpow_natCast]
    norm_num

end ATGNotes.Relay
