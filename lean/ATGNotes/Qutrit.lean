module

public import ATGNotes.BlockRank
public import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases

/-! Chapter 8. Reversible erasure decoders on the two surviving qutrits.
The common-leg calculation counts the dimensions in units of log₂ 3. -/
@[expose] public noncomputable section
namespace ATGNotes.Qutrit

abbrev F := ZMod 3
def enc (s t : F) : F × F × F := (t, s+t, s+2*t)
def decB (c d : F) := (2*c-d, d-c)
def decC (b d : F) := (d-2*b, d-b)
def decD (b c : F) := (c-b, c+b)

theorem decode :
    ∀ s t : F, let w := enc s t
               decB w.2.1 w.2.2 = (s,w.1) ∧
               decC w.1 w.2.2 = (s,w.2.1) ∧
               decD w.1 w.2.1 = (s,w.2.2) := by decide

/-- With s fixed, the lost leg takes each value exactly once. -/
theorem lost_uniform : ∀ s r : F,
    (enc s r).1 = r ∧ (enc s (r-s)).2.1 = r ∧
    (enc s (2*(r-s))).2.2 = r := by decide

theorem reversible : ∀ x y : F,
    (let w := enc (decB x y).1 (decB x y).2
     (w.2.1, w.2.2) = (x,y)) ∧
    (let w := enc (decC x y).1 ((decC x y).2-(decC x y).1)
     (w.1,w.2.2) = (x,y)) ∧
    (let w := enc (decD x y).1 (2*((decD x y).2-(decD x y).1))
     (w.1,w.2.1) = (x,y)) := by decide

def gate (p : F × F) := (p.1+p.2, p.1+2*p.2)
theorem double_link : ∀ a b : F, gate (gate (a,b)) = (-a,-b) := by decide

/-- Four candidate graph cuts, according to which side the two vertices join. -/
def cut (left right inter i j : ℕ) : ℕ :=
  min (min (i+j) (left-i+right-j))
      (min (left-i+j+inter) (i+(right-j)+inter))

/-- Linear rank of i+j observed legs of the six-leg code: the two local
slope variables are distinct, and two observations on a side reveal the common one. -/
def observed (i j : ℕ) : ℕ := min 1 i + min 1 j + if 2 ≤ max i j then 1 else 0

theorem one_link : ∀ i j : Fin 4, observed i j + observed (3-i.val) (3-j.val) =
    3 + cut 3 3 1 i j := by decide

theorem two_links : cut 2 2 2 1 1 = 2 ∧
    (∀ a b a' b' : F, (gate (gate (a,b))).1 = (gate (gate (a,b'))).1 ∧
     (gate (gate (a,b))).2 = (gate (gate (a',b))).2) := by decide

/-- A separating line must put the average of A,C strictly higher
than the average of B,D. This is impossible for a parallelogram. -/
theorem hidden {a b c d t : ℝ} (h : a+c = b+d) :
    ¬(t < a ∧ t < c ∧ b ≤ t ∧ d ≤ t) ∧
    ¬(t < b ∧ t < d ∧ a ≤ t ∧ c ≤ t) := by
  constructor <;> rintro ⟨h₁,h₂,h₃,h₄⟩ <;> linarith

theorem gap (w x y : ℝ) :
    max 0 (min (w+x) (w-x) - max y (-y)) +
    max 0 (min y (-y) - max (w+x) (w-x)) = max 0 (|w| - |x| - |y|) := by
  have mm (a b : ℝ) : min (a+b) (a-b) = a-|b| ∧ max (a+b) (a-b) = a+|b| := by
    rcases le_total 0 b with hb|hb
    · rw [abs_of_nonneg hb, min_eq_right (by linarith), max_eq_left (by linarith)]
      exact ⟨rfl,rfl⟩
    · rw [abs_of_nonpos hb, min_eq_left (by linarith), max_eq_right (by linarith)]
      constructor <;> ring
  have my : min y (-y) = -|y| := by simpa using (mm 0 y).1
  rw [(mm w x).1, (mm w x).2, my, ← abs_eq_max_neg]
  rcases le_total 0 w with hw|hw
  · rw [abs_of_nonneg hw, max_eq_left (show -|y|-(w+|x|) ≤ 0 by
      linarith [abs_nonneg y,abs_nonneg x]), add_zero]
  · rw [abs_of_nonpos hw, max_eq_left (show w-|x|-|y| ≤ 0 by
      linarith [abs_nonneg y,abs_nonneg x]), zero_add]
    congr 1
    ring

end ATGNotes.Qutrit
