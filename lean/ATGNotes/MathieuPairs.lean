module

public import ATGNotes.PositiveMoments
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Conditional sign classification of two WKB orders. The measure
representation and the strict monotonicity of the density ratio are
analytic hypotheses. Index n is the order of h^(2n). C n = (-1)^n B n.
Zero is handled with its own Wronskian, never by a divergent moment. -/
@[expose] public noncomputable section
namespace ATGNotes.MathieuPairs

open PositiveMoments MeasureTheory Set
variable {A C : ℕ → ℝ} {r s : ℕ}

def minor (A C : ℕ → ℝ) (r s : ℕ) :=
  A r*((-1:ℝ)^s*C s)-A s*((-1:ℝ)^r*C r)

def tabulates (A : ℕ → ℝ) (f : ℝ → ℝ) :=
  ∀ i : ℕ, 1 ≤ i → IntegrableOn (weight (2*i-2) f) (Ioi (0:ℝ)) ∧
    A i = mass (weight (2*i-2) f)

theorem entries_pos {f : ℝ → ℝ} (ta : tabulates A f)
    (ha : 0 < A 0) (hf : ∀ x, 0 < x → 0 < f x) (n : ℕ) : 0 < A n := by
  cases n with
  | zero => exact ha
  | succ i =>
    obtain ⟨h,e⟩ := ta (i+1) (by omega)
    rw [e]
    exact positive h fun x hx => mul_pos (pow_pos hx _) (hf x hx)

theorem rising {f g : ℝ → ℝ} (ta : tabulates A f) (tc : tabulates C g)
    (hg : ∀ x, 0 < x → 0 < g x)
    (ratio : StrictMonoOn (fun x => f x/g x) (Ioi (0:ℝ)))
    (hr : 1 ≤ r) (hs : r < s) : A r * C s < A s * C r := by
  obtain ⟨hf₁,e⟩ := ta r hr
  obtain ⟨hf₂,k⟩ := ta s (by omega)
  obtain ⟨hg₁,h⟩ := tc r hr
  obtain ⟨hg₂,l⟩ := tc s (by omega)
  rw [e,k,h,l]
  exact PositiveMoments.strict (by omega) hf₁ hg₁ hf₂ hg₂ hg ratio

theorem zero_two {u a da dc : ℝ} (hu : 0 < u) (ht : u < 1)
    (ha : A 2=a*A 0+u*(15-u^2)/(11520*(1-u^2)^2)*da)
    (hc : C 2=a*C 0+u*(15-u^2)/(11520*(1-u^2)^2)*dc)
    (hw : A 0*dc-da*C 0 < 0) : A 0*C 2 < A 2*C 0 := by
  have hu2 : u^2 < 1 := by nlinarith
  have hn : 0 < 1-u^2 := by linarith
  have hm : 0 < 15-u^2 := by linarith
  have p : 0 < u*(15-u^2)/(11520*(1-u^2)^2) := by positivity
  rw [ha,hc,← sub_neg]
  convert mul_neg_of_pos_of_neg p hw using 1
  ring

theorem parity (A C : ℕ → ℝ) (r s : ℕ) :
    (-1:ℝ)^s * minor A C r s =
    if r%2=s%2 then A r*C s-A s*C r else A r*C s+A s*C r := by
  unfold minor
  rw [neg_one_pow_eq_pow_mod_two s,neg_one_pow_eq_pow_mod_two r]
  have h : r%2=0 ∨ r%2=1 := by omega
  have g : s%2=0 ∨ s%2=1 := by omega
  rcases h with h|h <;> rcases g with g|g <;> simp [h,g] <;> ring

theorem opposite (ha : ∀ n, 0 < A n) (hc : ∀ n, 0 < C n) (hp : r%2≠s%2) :
    0 < (-1:ℝ)^s*minor A C r s := by
  rw [parity,ite_eq_right hp]
  exact add_pos (mul_pos (ha _) (hc _)) (mul_pos (ha _) (hc _))

theorem same (hc : ∀ n, 0 < C n)
    (h₂ : A 0*C 2 < A 2*C 0)
    (rise : ∀ {i j : ℕ}, 1 ≤ i → i < j → A i*C j < A j*C i)
    (hs : r < s) (hp : r%2=s%2) : (-1:ℝ)^s*minor A C r s < 0 := by
  rw [parity,ite_eq_left hp,sub_neg]
  by_cases hr : r=0
  · subst r
    rcases (show s=2 ∨ 2<s by omega) with e|h
    · rwa [e]
    have h₀ : A 0/C 0 < A 2/C 2 := (div_lt_div_iff₀ (hc _) (hc _)).mpr h₂
    have h₁ : A 2/C 2 < A s/C s := (div_lt_div_iff₀ (hc _) (hc _)).mpr (rise (by decide) h)
    exact (div_lt_div_iff₀ (hc _) (hc _)).mp (h₀.trans h₁)
  exact rise (by omega) hs

theorem reflected (ha : ∀ n, 0 < A n)
    (h₂ : C 0*A 2 < C 2*A 0)
    (rise : ∀ {i j : ℕ}, 1 ≤ i → i < j → C i*A j < C j*A i)
    (hs : r < s) (hp : r%2=s%2) : 0 < (-1:ℝ)^s*minor A C r s := by
  have t := same ha h₂ rise hs hp
  rw [parity,ite_eq_left hp] at t ⊢
  linarith

theorem centre (h : ∀ n, 0 < A n) :
    minor A A r s=0 ↔ r%2=s%2 := by
  by_cases hp : r%2=s%2
  · have hh := parity A A r s
    rw [ite_eq_left hp,mul_comm (A r),sub_self] at hh
    simp only [neg_one_pow_mul_eq_zero_iff] at hh
    exact iff_of_true hh hp
  · have ne := (opposite h h hp).ne'
    exact iff_of_false (fun e => ne (by rw [e,mul_zero])) hp

theorem extract {a b c d x y v w : ℝ}
    (h : (a*x+b*y)*(c*v+d*w)-(c*x+d*y)*(a*v+b*w) ≠ 0) :
    a*d-b*c ≠ 0 := by
  have e : (a*x+b*y)*(c*v+d*w)-(c*x+d*y)*(a*v+b*w)=(a*d-b*c)*(x*w-y*v) := by ring
  rw [e] at h
  exact left_ne_zero_of_mul h

/-- A direct check of the first two genuinely quantum rows. -/
theorem pair₁₂ {u : ℝ} (hu : u^2 < 1) :
    (u/(96*(1-u^2))) * (u*(15-u^2)/(11520*(1-u^2)^2)) -
    (1/48)*((4*u^4-153*u^2-75)/(92160*(u^2-1)^3)) =
    (31*u^2+25)/(1474560*(u^2-1)^3) := by
  have h : 0 < 1-u^2 := by linarith
  rw [show u^2-1= -(1-u^2) by ring]
  field_simp
  ring

/-- For positive energy the classification includes the classical
order. The second seed is separate and follows from zero_two. -/
theorem classify {f g : ℝ → ℝ} (ta : tabulates A f) (tc : tabulates C g)
    (hf : ∀ x, 0 < x → 0 < f x) (hg : ∀ x, 0 < x → 0 < g x)
    (ha : 0 < A 0) (hc : 0 < C 0)
    (ratio : StrictMonoOn (fun x => f x/g x) (Ioi (0:ℝ)))
    (seed : A 0*C 2 < A 2*C 0) (h : r < s) :
    minor A C r s ≠ 0 ∧
    ((-1:ℝ)^s*minor A C r s < 0 ↔ r%2=s%2) := by
  have ap := entries_pos ta ha hf
  have cp := entries_pos tc hc hg
  by_cases e : r%2 = s%2
  · have t := same cp seed (fun a b => rising ta tc hg ratio a b) h e
    exact ⟨fun z => t.ne (by rw [z,mul_zero]),iff_of_true t e⟩
  have t := opposite ap cp e
  exact ⟨fun z => t.ne' (by rw [z,mul_zero]),iff_of_false (not_lt.mpr t.le) e⟩

end ATGNotes.MathieuPairs
