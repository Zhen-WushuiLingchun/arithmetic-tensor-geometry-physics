module

public import ATGNotes.EnergyGrowth
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! The passage from the crossing region for exact energy types to
two-temperature inequalities. The crossing and Gibbs variational principles
are inputs. Samples may be the finite-support rational types of chapter 13. -/
@[expose] public noncomputable section
namespace ATGNotes.Temperatures

structure Sample where
  entropy : ℝ
  energy : ℝ
  hH : 0 ≤ entropy
  hE : 0 ≤ energy

def work (T : ℝ) (p : Sample) := T*p.entropy - p.energy

def Gibbs (P : Set Sample) (x v : ℝ) :=
  IsLUB (work x '' P) v

def Region (t u r s : ℝ) :=
  t+u ≤ max r s ∨ 2*(t^2+u^2) ≤ r^2+s^2

def Caps (P Q : Set Sample) (a b f g : ℝ) :=
  ∀ p ∈ P, ∀ q ∈ Q, ∀ δ r s : ℝ, 0 ≤ r → 0 ≤ s →
    a*r=p.energy+q.energy+δ+f → b*s=p.energy+q.energy-δ+g →
    Region p.entropy q.entropy r s

theorem shift (e h j s : ℤ) (hj : 0 ≤ j) (he : j < 2*h) :
    e+h+s-j ≤ e+h+s ∧ e-h-s+j ≤ e+h-s-1 ∧
    (s=e+h → e-h-s+j < 0 ∧ e+h+s-j ≤ 2*(h+e)) := by omega

theorem sum_rate {t u r s : ℝ} (ht : 0 ≤ t) (hu : 0 ≤ u) (h : Region t u r s) :
    (t+u)^2 ≤ r^2+s^2 := by
  rcases h with h|h
  · rcases le_max_iff.mp h with h|h
    · nlinarith [sq_nonneg s]
    · nlinarith [sq_nonneg r]
  · linarith [sq_nonneg (t-u)]

theorem equal_rate {t u r : ℝ} (ht : 0 ≤ t) (hu : 0 ≤ u) (h : Region t u r r) :
    t^2+u^2 ≤ r^2 := by
  rcases h with h|h
  · rw [max_self] at h
    nlinarith
  · linarith

theorem linear {t u r x y T : ℝ} (hT : 0 < T) (hr : 0 ≤ r)
    (hs : T^2=x^2+y^2) (h : t^2+u^2 ≤ r^2) : x*t+y*u ≤ T*r := by
  have hi : (x*t+y*u)^2 ≤ (T*r)^2 := by
    rw [mul_pow,hs]
    nlinarith [sq_nonneg (x*u-y*t),
      mul_le_mul_of_nonneg_left h (add_nonneg (sq_nonneg x) (sq_nonneg y))]
  nlinarith [mul_nonneg hT.le hr]

variable {P Q : Set Sample} {a b x y z f g T : ℝ}

theorem sup_pair (hp : Gibbs P x f) (hq : Gibbs Q y g)
    (h : ∀ p ∈ P, ∀ q ∈ Q, work x p + work y q ≤ z) : f+g ≤ z := by
  refine le_sub_iff_add_le.mp (hp.2 ?_)
  rintro _ ⟨p,hp',rfl⟩
  apply le_sub_iff_add_le.mpr
  rw [add_comm]
  refine le_sub_iff_add_le.mp (hq.2 ?_)
  rintro _ ⟨q,hq',rfl⟩
  rw [le_sub_iff_add_le,add_comm]
  exact h p hp' q hq'

theorem orthogonal (hp : Gibbs P x f) (hq : Gibbs Q y g)
    (hT : 0 < T) (hs : T^2=x^2+y^2) (hz : 0 ≤ z)
    (cap : Caps P Q T T z z) : f+g ≤ z := by
  refine sup_pair hp hq fun p h1 q h2 => ?_
  let r := (p.energy+q.energy+z)/T
  have hr : 0 ≤ r := div_nonneg (add_nonneg (add_nonneg p.hE q.hE) hz) hT.le
  have he : T*r = p.energy+q.energy+z := mul_div_cancel₀ _ hT.ne'
  have hc := cap p h1 q h2 0 r r hr hr (by simpa using he) (by simpa using he)
  have hv := linear hT hr hs (equal_rate p.hH q.hH hc)
  unfold work
  linarith

theorem tilt {h t u : ℝ} (ha : 0 < a) (hb : 0 < b) (hT : 0 < T)
    (he : T^2=a^2+b^2) (ht : 0 ≤ t) (hu : 0 ≤ u)
    (hh : 0 ≤ 2*h+f+g)
    (hcap : ∀ δ r s, 0 ≤ r → 0 ≤ s → a*r=h+δ+f → b*s=h-δ+g → Region t u r s) :
    T*(t+u) ≤ 2*h+f+g := by
  let c := (2*h+f+g)/T^2
  have hc : 0 ≤ c := div_nonneg hh (sq_nonneg _)
  have ht2 : c*T^2 = 2*h+f+g := div_mul_cancel₀ _ (by positivity)
  have he' := ht2
  rw [he] at he'
  let δ := c*a^2-h-f
  have hf : a*(c*a) = h+δ+f := by unfold δ; ring
  have hg : b*(c*b) = h-δ+g := by unfold δ; linarith
  have hr := hcap δ (c*a) (c*b) (by positivity) (by positivity) hf hg
  have hsq := sum_rate ht hu hr
  have hub : (t+u)^2 ≤ (c*T)^2 := by
    rw [mul_pow,he]
    nlinarith
  have hx : t+u ≤ c*T := by nlinarith [mul_nonneg hc hT.le]
  nlinarith [mul_le_mul_of_nonneg_left hx hT.le]

theorem shifted (ha : 0 < a) (hb : 0 < b) (hT : 0 < T) (he : T^2=a^2+b^2)
    (hf : 0 ≤ f) (hg : 0 ≤ g)
    (hp : Gibbs P (T/2) x) (hq : Gibbs Q (T/2) y)
    (cap : Caps P Q a b f g) : 2*x+2*y ≤ f+g := by
  have hv : x+y ≤ (f+g)/2 := by
    refine sup_pair hp hq fun p h1 q h2 => ?_
    have hm := tilt (h:=p.energy+q.energy) (f:=f) (g:=g)
      ha hb hT he p.hH q.hH (by linarith [p.hE,q.hE]) (cap p h1 q h2)
    unfold work
    linarith
  linarith

/-- Final rational certificate for the missing Gibbs weight. The lower
    bound on Y^99 follows from the first two-temperature inequality and
    the prescribed low-energy degeneracies. -/
theorem uncovered {Y b : ℝ} (hy : 0 < Y) (hb : b < 64936)
    (hh : (2934:ℝ)^140 ≤ Y^99) : 0.189 < 1-b/Y := by
  have h : ((64936:ℝ)*1000)^99 < 2934^140 * 811^99 := by norm_num
  have hm := mul_le_mul_of_nonneg_right hh (show (0:ℝ) ≤ 811^99 by positivity)
  rw [← mul_pow] at hm
  have hx : (64936:ℝ)*1000 < Y*811 := by
    by_contra! h'
    have hp := pow_le_pow_left₀ (show (0:ℝ) ≤ Y*811 by positivity) h' 99
    exact (not_lt.mpr (hm.trans hp)) h
  have hv : b/Y < 1-0.189 := (div_lt_iff₀ hy).mpr (by linarith)
  linarith

end ATGNotes.Temperatures
