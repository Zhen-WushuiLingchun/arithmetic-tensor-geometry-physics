module

public import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Chapter 16. Exact integer certification of positivity for finite
tridiagonal charge Hamiltonians, and the elementary tail inequality.
The application of the variational principle to the infinite Hamiltonian
is given in the text. -/
@[expose] public noncomputable section
namespace ATGNotes.Transmon

def front (d : List ℤ) (x : ℕ → ℝ) : ℝ :=
  match d with
  | [] => 0
  | _::_ => x 0

def tail (x : ℕ → ℝ) : ℕ → ℝ := fun n => x (n+1)

def live : List ℤ → (ℕ → ℝ) → Prop
  | [], _ => False
  | _::d, x => x 0 ≠ 0 ∨ live d (tail x)

def form (z : ℤ) : List ℤ → (ℕ → ℝ) → ℝ
  | [], _ => 0
  | d::ds, x =>
     d * (x 0)^2 - 2*z*x 0 * front ds (tail x) + form z ds (tail x)

def adjusted (z a b : ℤ) (d : List ℤ) (x : ℕ → ℝ) :=
  form z d x - (z:ℝ)^2*a/b * (front d x)^2

def test (z : ℤ) : ℤ → ℤ → List ℤ → Bool
  | _,_,[] => true
  | a,b,d::ds =>
    let e := d*b-z^2*a
    decide (0 < e) && test z b e ds

theorem inactive (z : ℤ) (d : List ℤ) (x : ℕ → ℝ) (h : ¬live d x) :
    front d x = 0 ∧ form z d x = 0 := by
  induction d generalizing x with
  | nil => exact ⟨rfl,rfl⟩
  | cons c d ih =>
    simp only [live,not_or,not_not] at h
    simp [front,h.1,form,(ih (tail x) h.2).2]

theorem step (z a b d : ℤ) (ds : List ℤ) (x : ℕ → ℝ)
    (hb : 0 < b) (hc : 0 < d*b-z^2*a) :
    let r := ((d:ℝ)*b-(z:ℝ)^2*a)/b
    adjusted z a b (d::ds) x =
      (r*x 0-z*front ds (tail x))^2/r + adjusted z b (d*b-z^2*a) ds (tail x) := by
  have h : 0 < (d:ℝ)*b-(z:ℝ)^2*a := by exact_mod_cast hc
  dsimp only
  rw [adjusted,form,front,adjusted]
  push_cast
  field_simp
  ring

def insert (v : ℝ) (x : ℕ → ℝ) : ℕ → ℝ
  | 0 => v
  | n+1 => x n

theorem test_iff (z a b : ℤ) (d : List ℤ) (hb : 0 < b) :
    test z a b d = true ↔ ∀ x, live d x → 0 < adjusted z a b d x := by
  induction d generalizing a b with
  | nil => simp [test,live]
  | cons c d ih =>
    simp only [test, Bool.and_eq_true,decide_eq_true_eq]
    let p := ((c:ℝ)*b-(z:ℝ)^2*a)/b
    have bp : 0 < (b:ℝ) := by exact_mod_cast hb
    have hp : 0 < c*b-z^2*a ↔ 0 < p := by
      rw [show p = _ from rfl,lt_div_iff₀ bp,zero_mul]
      exact_mod_cast Iff.rfl
    constructor
    · rintro ⟨he,hrest⟩ x hx
      have pp := hp.mp he
      rw [step z a b c d x hb he]
      by_cases h : live d (tail x)
      · exact add_pos_of_nonneg_of_pos (div_nonneg (sq_nonneg _) pp.le)
          ((ih b _ he).mp hrest _ h)
      obtain ⟨hz,hf⟩ := inactive z d _ h
      have hx0 := (show x 0 ≠ 0 ∨ live d (tail x) from hx).resolve_right h
      rw [adjusted,hz,hf]
      change 0 < (p*x 0-z*0)^2/p + _
      simp only [mul_zero,sub_zero,zero_pow (by decide : 2 ≠ 0),add_zero]
      exact div_pos (sq_pos_of_ne_zero (mul_ne_zero pp.ne' hx0)) pp
    · intro h
      have no : ¬live d (fun _ => 0) := by
        clear h ih
        induction d with
        | nil => simp [live]
        | cons t s ih =>
          rw [live]
          exact fun h => h.elim (fun hn => hn rfl) ih
      have first := h (insert 1 (fun _ => 0)) (Or.inl one_ne_zero)
      obtain ⟨hz,hf⟩ := inactive z _ _ no
      have pp : 0 < p := by
        rw [adjusted,form,show tail (insert 1 (fun _ => 0)) = (fun _ => 0) from rfl,
          hz,hf,front,insert] at first
        have e : p=(c:ℝ)-(z:ℝ)^2*a/b := by unfold p; field_simp
        rw [e]
        simpa using first
      have he := hp.mpr pp
      refine ⟨he,(ih b _ he).mpr ?_⟩
      intro x hx
      have h0 := h (insert (z*front d x / p) x) (Or.inr hx)
      rw [step z a b c d _ hb he] at h0
      change 0 < (p*(z*front d x / p)-z*front d x)^2/p +
        adjusted z b (c*b-z^2*a) d x at h0
      simpa [mul_div_cancel₀ _ pp.ne'] using h0

theorem first_test (z : ℤ) (d : List ℤ) :
    test z 0 1 d = true ↔ ∀ x, live d x → 0 < form z d x := by
  simpa [adjusted] using test_iff z 0 1 d (by decide)

theorem tail_square (x y δ : ℝ) (h : 0 < δ) :
    0 ≤ δ*y^2-x*y+x^2/(4*δ) := by
  have he : δ*y^2-x*y+x^2/(4*δ) = (2*δ*y-x)^2/(4*δ) := by field_simp; ring
  rw [he]
  positivity

def D : ℤ := 10^20
def S : ℤ := 1978*D
def hopping : ℤ := S/2

def diagonal (g m wall : ℤ) : List ℤ := (List.range 33).map fun (i : ℕ) =>
  let j : ℤ := (i:ℤ)-16
  S + (S/50)*(2*j-g)^2 - 1978*m - (if i=0 ∨ i=32 then wall else 0)

def bracket (g m : ℤ) : Prop :=
  (∀ x, live (diagonal g m (25*D)) x → 0 < form hopping (diagonal g m (25*D)) x) ∧
  ¬(∀ x, live (diagonal g (m+1) 0) x → 0 < form hopping (diagonal g (m+1) 0) x)

set_option maxRecDepth 8000 in
set_option maxHeartbeats 1200000 in
theorem integer_certificate :
    bracket 0 19486440906866425448 ∧ bracket 1 19486442030631681433 := by
  simp only [bracket, ← first_test]
  decide +kernel

theorem endpoint_scaling :
    (1:ℚ)/(4*((2*16+1)^2/50-2))=25/1978 ∧
    S/50*50=S ∧ 2*hopping=S := by norm_num [hopping,S,D]

theorem subtract (a b : ℝ)
    (ha : 19486440906866425448 < a*10^20 ∧ a*10^20 ≤ 19486440906866425449)
    (hb : 19486442030631681433 < b*10^20 ∧ b*10^20 ≤ 19486442030631681434) :
    1123765255984 < (b-a)*10^20 ∧ (b-a)*10^20 < 1123765255986 := by
  constructor <;> linarith

end ATGNotes.Transmon
