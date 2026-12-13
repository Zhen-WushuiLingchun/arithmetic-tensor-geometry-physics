module

public import ATGNotes.ThreeSites
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

/-! Two pairings in four laboratories. Exact contractions and the signed two-level
identity are elementary. The last two statements isolate the analytic estimate
after reduction to principal two-dimensional blocks. -/
@[expose] public noncomputable section
namespace ATGNotes.Pairing

variable {I : Type} [DecidableEq I]
abbrev Wave (J : Type) := J → J → J → J → ℚ

def horiz : Wave I := fun a b c d => if b = a then (if d = c then 1 else 0) else 0
def vert : Wave I := fun a b c d => if d = a then (if c = b then 1 else 0) else 0
def target : Wave I := fun a b c d => if c = a then (if d = b then 1 else 0) else 0

variable [Fintype I]
def overlap (u v : Wave I) : ℚ :=
  ∑ a, ∑ b, ∑ c, ∑ d, u a b c d * v a b c d

theorem horiz_eval (x : Wave I) :
    overlap horiz x = ∑ a, ∑ c, x a a c c := by
  simp [overlap, horiz, ite_mul]

theorem vert_eval (x : Wave I) :
    overlap vert x = ∑ a, ∑ b, x a b b a := by
  simp [overlap, vert, ite_mul]

theorem target_eval (x : Wave I) :
    overlap target x = ∑ a, ∑ b, x a b a b := by
  simp [overlap, target, ite_mul]

theorem equal_pairings (I : Type) [DecidableEq I] [Fintype I] :
    overlap (horiz : Wave I) horiz = (Fintype.card I : ℚ)^2 ∧
    overlap (vert : Wave I) vert = (Fintype.card I : ℚ)^2 ∧
    overlap (target : Wave I) target = (Fintype.card I : ℚ)^2 := by
  rw [horiz_eval, vert_eval, target_eval]
  simp [horiz, vert, target, sq]

theorem mixed_pairings (I : Type) [DecidableEq I] [Fintype I] :
    overlap (horiz : Wave I) vert = (Fintype.card I : ℚ) ∧
    overlap (horiz : Wave I) target = (Fintype.card I : ℚ) ∧
    overlap (vert : Wave I) target = (Fintype.card I : ℚ) := by
  rw [horiz_eval, horiz_eval, vert_eval]
  simp [vert, target, eq_comm]

def unsignedOut : Wave Bool := fun a b c d => (horiz a b c d + vert a b c d) / 4

/-- The control is prepared and tested in the equal superposition. -/
theorem unsigned_experiment :
    overlap unsignedOut unsignedOut = 3/4 ∧
    (overlap target unsignedOut / 2)^2 = 1/4 ∧
    (overlap target unsignedOut / 2)^2 / overlap unsignedOut unsignedOut = 1/3 := by
  norm_num [overlap, unsignedOut, target, horiz, vert, Fintype.sum_bool]

def J (a b : Bool) : ℚ := if a = b then 0 else if a then -1 else 1
def singlets : Wave Bool := fun a b c d => J a d * J c b

theorem signed_identity (a b c d : Bool) :
    horiz a b c d + singlets a b c d = target a b c d := by
  cases a <;> cases b <;> cases c <;> cases d <;> norm_num [horiz, singlets, J, target]

def signedOut : Wave Bool := fun a b c d => (horiz a b c d + singlets a b c d) / 4

theorem signed_experiment :
    overlap singlets singlets = 4 ∧ overlap horiz singlets = -2 ∧
    overlap signedOut signedOut = 1/4 ∧
    (overlap target signedOut / 2)^2 / overlap signedOut signedOut = 1 := by
  norm_num [overlap, signedOut, target, horiz, singlets, J, Fintype.sum_bool]

/-- Independent signs with a product sign on the last port. -/
def sign (r : Bool) : ℚ := if r then -1 else 1
def entry (r₀ r₁ i : Bool) := if i then sign r₁ else sign r₀
theorem sign_average (i j k : Bool) :
    (∑ a : Bool, ∑ b : Bool, ∑ c : Bool, ∑ d : Bool,
      entry a b i * entry c d j * (entry a b k * entry c d k)) =
        if i = k ∧ j = k then 16 else 0 := by
  cases i <;> cases j <;> cases k <;> norm_num [Fintype.sum_bool, entry, sign]

/-- Scalar part of the projection estimate. E is the squared energy in the
principal columns, Q in the orthogonal columns, h the mixing probability,
z the discrepancy and c the real cross term after applying Cauchy–Schwarz. -/
theorem block_bound (s h E Q z c p r : ℝ)
    (hs : 0 ≤ s) (hs' : s < 1) (hh : 0 ≤ h)
    (hQ : 0 ≤ Q) (hE : E + Q ≤ 2) (hz : z^2 = E - 2*s)
    (hc : c^2 ≤ 8*s^2*h*(1-h)*z^2*Q)
    (hr : s*p - 2*r ≤ h*s*(E-2)+(1-h)*(1+s)*Q+c) :
    (p-2*s*r)/(1-s^2) ≤ p+2*s := by
  have hp : 0 < 1-s^2 := by nlinarith
  have h1 : 8*s^2*(1-h) ≤ 4*(1+s)^2 := by
    nlinarith [mul_nonneg (sq_nonneg s) hh]
  have h2 : c^2 ≤ ((1+s)*(h*Q+z^2))^2 := by
    calc
      _ ≤ 8*s^2*h*(1-h)*z^2*Q := hc
      _ = 8*s^2*(1-h)*(h*Q*z^2) := by ring
      _ ≤ 4*(1+s)^2*(h*Q*z^2) := mul_le_mul_of_nonneg_right h1 (by positivity)
      _ ≤ _ := by
        have := mul_nonneg (sq_nonneg (1+s)) (sq_nonneg (h*Q-z^2))
        linarith only [this]
  have h3 : c ≤ (1+s)*(h*Q+z^2) := by
    have h0 : 0 ≤ (1+s)*(h*Q+z^2) := by positivity
    nlinarith
  have h4 : h*s*(E-2) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (by positivity) (by linarith)
  have h5 : s*p-2*r ≤ 2*(1-s^2) := by
    have h6 := mul_le_mul_of_nonneg_left
      (show Q+z^2 ≤ 2-2*s by linarith) (show 0 ≤ 1+s by positivity)
    linarith only [hr, h3, h4, h6]
  rw [div_le_iff₀ hp]
  linarith only [mul_le_mul_of_nonneg_left h5 hs]

/-- The sum over principal blocks. Inputs include the singular-value bound
and the projected column norms; they are not assumed as global axioms. -/
theorem sum_bound {J : Type} [Fintype J] (f p s : J → ℝ)
    (hf : ∀ i, f i ≤ p i + 2*s i) (hp : ∑ i, p i = 2) (hs : ∑ i, s i ≤ 1) :
    ∑ i, f i ≤ 4 := by
  calc
    _ ≤ ∑ i, (p i+2*s i) := Finset.sum_le_sum (fun i _ => hf i)
    _ ≤ 4 := by rw [Finset.sum_add_distrib, ← Finset.mul_sum, hp]; linarith

end ATGNotes.Pairing
