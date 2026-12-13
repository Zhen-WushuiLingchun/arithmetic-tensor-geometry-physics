module

public import ATGNotes.ThreeSites
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

@[expose] public noncomputable section

namespace ATGNotes.ThreeTables

/-- Seven bilinear products instead of eight, with row-major output. -/
theorem seven {R : Type*} [Ring R] (a b c d e f g h : R) :
    let u := (a+d)*(e+h)
    let v := (c+d)*e
    let w := a*(f-h)
    let x := d*(g-e)
    let y := (a+b)*h
    let z := (c-a)*(e+f)
    let t := (b-d)*(g+h)
    (u+x-y+t, w+y, v+x, u-v+w+z) = (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h) := by
  simp only [Prod.mk.injEq, add_mul, mul_add, sub_mul, mul_sub]
  exact ⟨by abel, by abel, by abel, by abel⟩

/-- The tensor with indices (i,j), (j,k), (k,i), seen from the first site. -/
def triangle : Matrix (Bool × Bool) ((Bool × Bool) × (Bool × Bool)) ℂ :=
  Matrix.of fun a bc =>
    if a.2 = bc.1.1 ∧ bc.1.2 = bc.2.1 ∧ bc.2.2 = a.1 then 1 else 0

theorem triangle_rank : triangle.rank = 4 := by
  have h : triangle.submatrix id (fun a : Bool × Bool => ((a.2, false), (false, a.1))) = 1 := by
    ext ⟨i,j⟩ ⟨k,l⟩
    cases i <;> cases j <;> cases k <;> cases l <;> simp [triangle]
  simpa using ThreeSites.full_rows triangle _ h

def phaseState (z : ℂ) (a b c : Bool) : ℂ :=
  (if a then z else 1) * ThreeSites.shared a b c

theorem filter_inverse (z : ℂ) (hz : z ≠ 0) (a b c : Bool) :
    (if a then z⁻¹ else 1) * phaseState z a b c = ThreeSites.shared a b c := by
  cases a <;> simp [phaseState, hz]

/-- Real and imaginary parts of (3+4i)^n carry one residue class. -/
theorem residue (n : ℕ) : ∃ x y : ℤ,
    (3+4*Complex.I)^n = (x : ℂ) + (y : ℂ)*Complex.I ∧ (x+2*y)%5 = 1 := by
  induction n with
  | zero => exact ⟨1, 0, by simp, by decide⟩
  | succ n ih =>
    obtain ⟨x,y,h,e⟩ := ih
    refine ⟨3*x-4*y, 4*x+3*y, ?_, ?_⟩
    · rw [pow_succ,h]
      push_cast
      linear_combination (4 * (y : ℂ)) * Complex.I_sq
    · omega

def phase : ℂ := (3 + 4 * Complex.I) / 5

theorem unit : Complex.normSq phase = 1 := by
  norm_num [phase, Complex.normSq_apply, Complex.div_re, Complex.div_im]

theorem never_exact (n : ℕ) (hn : 0 < n) : phase ^ n ≠ 1 := by
  intro e
  obtain ⟨x,y,h,r⟩ := residue n
  have eq : (x : ℂ) + (y : ℂ) * Complex.I = (↑((5 : ℤ)^n) : ℂ) := by
    rw [← h]
    unfold phase at e
    rw [div_pow, div_eq_iff (pow_ne_zero _ (by norm_num : (5 : ℂ) ≠ 0)), one_mul] at e
    push_cast
    exact e
  have parts (a b c : ℤ) (h : (a : ℂ) + b * Complex.I = c) : a = c ∧ b = 0 := by
    constructor
    · simpa using congrArg Complex.re h
    · simpa using congrArg Complex.im h
  obtain ⟨hx,hy⟩ := parts _ _ _ eq
  rw [hx, hy, mul_zero, add_zero, Int.emod_eq_zero_of_dvd
    (dvd_pow_self _ hn.ne')] at r
  contradiction

/-- Four X-basis outcomes of odd parity have amplitude (1-z)/4.
Here is the Born-rule sum after extracting the common factor. -/
theorem parity_loss (z : ℂ) :
    4 * Complex.normSq ((1 - z)/4) = Complex.normSq (1 - z) / 4 := by
  rw [map_div₀]
  norm_num
  ring

/-- A quadratic relation as a linear test of a tensor square. -/
theorem lift_quadratic (a b c x y : ℂ) :
    a*x^2 + b*x*y + c*y^2 = a*(x*x) + b*(x*y) + c*(y*y) := by ring

/-- The two-error example. In the lecture u = 2^b, t = 2^(-b). -/
def core (u t : ℂ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![1, 0, -u^2; -t, 1, 0; 0, -t, 1]

theorem errors (u t : ℂ) :
    core u t + !![0, 0, u^2; 0, 0, 0; 0, 0, 0] +
      !![0, 0, 0; t, 0, 0; 0, t, 0] = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [core]

theorem core_rank (u t : ℂ) (ht : u*t = 1) : (core u t).rank = 2 := by
  let L : Matrix (Fin 3) (Fin 2) ℂ := !![-u, -u^2; 1, 0; 0, 1]
  let R : Matrix (Fin 2) (Fin 3) ℂ := !![-t, 1, 0; 0, -t, 1]
  have h : core u t = L * R := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [core, L, R, Matrix.mul_apply, Fin.sum_univ_two, ht]
    linear_combination -u * ht
  have w := (core u t).rank_submatrix_le ![1,2] ![1,2]
  let A : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; t, 1]
  have hw : A * (core u t).submatrix ![1,2] ![1,2] = 1 := by
    ext i j
    rw [Matrix.mul_apply, Fin.sum_univ_two]
    fin_cases i <;> fin_cases j <;> simp [core, A]
  apply le_antisymm
  · rw [h]
    simpa using (Matrix.rank_mul_le_left L R).trans L.rank_le_card_width
  · have lower := (Matrix.rank_mul_le_right A _).trans w
    rw [hw, Matrix.rank_one] at lower
    simpa using lower

end ATGNotes.ThreeTables
