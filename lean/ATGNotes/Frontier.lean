module

public import ATGNotes.Pairing
public import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! A tagged preparation followed by a single projection. The normalized real
amplitudes below apply to an attaining family with overlap 2/k - 1 and equal
target amplitudes 1/√D on the two branches. No extra random rejection. -/
@[expose] public noncomputable section
namespace ATGNotes.Frontier

/-- Projection of a pair of principal vectors. The minus term at s = 1 is absent. -/
theorem short_block (s u v : ℝ) (hs : 0 ≤ s) (hle : s ≤ 1)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (htr : v ≤ 4*(1-s)) :
    u / (2*(1+s)) + v / (2*(1-s)) ≤ (u+v)/2 + 2*s := by
  have hp : u / (2*(1+s)) ≤ u/2 := by
    rw [div_le_iff₀ (by positivity)]
    nlinarith
  rcases hle.eq_or_lt with h | h
  · rw [h] at hp htr ⊢
    simp only [sub_self, mul_zero, div_zero, add_zero]
    linarith
  have hm : v / (2*(1-s)) ≤ v/2+2*s := by
    rw [div_le_iff₀ (by linarith : 0 < 2*(1-s))]
    linarith only [mul_le_mul_of_nonneg_left htr hs]
  linarith

def passed (k a b x y : ℝ) :=
  (a*x)^2 + (b*y)^2 + 2*(2/k-1)*(a*x)*(b*y)

def joint (D a b x y : ℝ) := (a*x+b*y)^2 / D

theorem joint_le {D a b x y : ℝ} (hD : 0 < D)
    (ha : a^2+b^2=1) (hx : x^2+y^2=1) :
    joint D a b x y ≤ 1 / D := by
  unfold joint
  apply div_le_div_of_nonneg_right _ hD.le
  have h : (a^2+b^2)*(x^2+y^2)=1 := by rw [ha,hx,one_mul]
  nlinarith [sq_nonneg (a*y-b*x)]

/-- Conditional upper bound given the two separate witnesses, one on F and one on pF. -/
theorem upper {p F k D : ℝ} (hp : 0 < p) (hD : 0 < D)
    (h₁ : F ≤ k/D) (h₂ : p*F ≤ 1/D) :
    p*F ≤ min (k*p) 1 / D := by
  rw [← min_div_div_right hD.le]
  refine le_min ?_ h₂
  rw [mul_comm k, mul_div_assoc]
  exact mul_le_mul_of_nonneg_left h₁ hp.le

theorem split_unit (t : ℝ) (ht : t ∈ Set.Icc (0:ℝ) 1) :
    ∃ a b : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ a^2+b^2=1 ∧ 4*a^2*b^2=t := by
  have hu : 0 ≤ 1-t := sub_nonneg.mpr ht.2
  let u := Real.sqrt (1-t)
  have hsq : u^2=1-t := Real.sq_sqrt hu
  have hu0 : 0 ≤ u := Real.sqrt_nonneg _
  have hu1 : u ≤ 1 := by nlinarith [ht.1]
  refine ⟨Real.sqrt ((1-u)/2), Real.sqrt ((1+u)/2),
    Real.sqrt_nonneg _, Real.sqrt_nonneg _, ?_, ?_⟩
  · rw [Real.sq_sqrt (by linarith : 0 ≤ (1-u)/2),
      Real.sq_sqrt (by positivity : 0 ≤ (1+u)/2)]
    ring
  · rw [Real.sq_sqrt (by linarith : 0 ≤ (1-u)/2),
      Real.sq_sqrt (by positivity : 0 ≤ (1+u)/2)]
    nlinarith

/-- Every point on the envelope is attained in the stated Gram model.
This construction works for k = 1, 2, 4, including the two one-letter cases. -/
theorem attain (k D p : ℝ) (hk : 1 ≤ k) (hp : 0 < p) (hp' : p ≤ 1) :
    ∃ a b x y : ℝ,
      a^2+b^2=1 ∧ x^2+y^2=1 ∧ passed k a b x y = p ∧
      joint D a b x y = min (k*p) 1 / D := by
  have hk0 : 0 < k := by linarith
  by_cases h : k*p ≤ 1
  · obtain ⟨a,b,_,_,hab,hw⟩ := split_unit (k*p) ⟨by positivity,h⟩
    refine ⟨a,b,b,a,hab,by linarith,?_,?_⟩
    · unfold passed
      field_simp
      linarith
    · rw [joint, min_eq_left h, ← hw]
      ring
  · have hk1 : 0 < k-1 := by nlinarith
    have ht : k*(1-p)/(k-1) ∈ Set.Icc (0:ℝ) 1 := by
      constructor
      · exact div_nonneg (mul_nonneg hk0.le (by linarith)) hk1.le
      · rw [div_le_iff₀ hk1]
        linarith
    obtain ⟨a,b,_,_,hab,hw⟩ := split_unit _ ht
    rw [eq_div_iff hk1.ne'] at hw
    refine ⟨a,b,a,b,hab,hab,?_,?_⟩
    · unfold passed
      have he : (a^2+b^2)^2=1 := by rw [hab,one_pow]
      field_simp
      linear_combination k * he - hw
    · rw [joint, min_eq_right (le_of_not_ge h)]
      congr 1
      rw [← sq, ← sq, hab, one_pow]

end ATGNotes.Frontier
