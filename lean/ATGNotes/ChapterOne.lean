module

public import ATGNotes.ThreeTables
public import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

@[expose] public noncomputable section
namespace ATGNotes.ChapterOne
open Matrix

/-- The same signed matrix over two different fields. -/
def signs (K : Type*) [Field K] : Matrix (Fin 2) (Fin 2) K := !![1,-1; 1,1]

theorem signed_rank_complex : (signs ℂ).rank = 2 := by
  let A : Matrix (Fin 2) (Fin 2) ℂ := !![1/2,1/2; -1/2,1/2]
  have e : A * signs ℂ = 1 := by
    ext i j
    rw [Matrix.mul_apply, Fin.sum_univ_two]
    fin_cases i <;> fin_cases j <;> norm_num [A, signs]
  have h := Matrix.rank_mul_le_right A (signs ℂ)
  rw [e, Matrix.rank_one] at h
  simpa using le_antisymm (signs ℂ).rank_le_card_height h

theorem signed_rank_mod_two : (signs (ZMod 2)).rank = 1 := by
  let A : Matrix (Fin 2) (Fin 1) (ZMod 2) := Matrix.of fun _ _ => 1
  let B : Matrix (Fin 1) (Fin 2) (ZMod 2) := Matrix.of fun _ _ => 1
  have e : signs (ZMod 2) = A * B := by
    ext i j
    fin_cases i <;> fin_cases j <;> decide
  have h : (signs (ZMod 2)).submatrix (fun _ : Fin 1 => 0) (fun _ : Fin 1 => 0) = 1 := by
    ext i j
    fin_cases i
    fin_cases j
    decide
  have low := (signs (ZMod 2)).rank_submatrix_le (fun _ : Fin 1 => 0) (fun _ : Fin 1 => 0)
  rw [h, Matrix.rank_one] at low
  apply le_antisymm
  · rw [e]
    simpa using (Matrix.rank_mul_le_left A B).trans A.rank_le_card_width
  · simpa using low

/-- The two nonzero slices on A. -/
def W (a b c : Bool) : ℂ := if
    (a ∧ ¬b ∧ ¬c) ∨ (¬a ∧ b ∧ ¬c) ∨ (¬a ∧ ¬b ∧ c) then 1 else 0

def bit (v a : Bool) : ℂ := if v = a then 1 else 0

theorem W_three_terms (a b c : Bool) :
    W a b c = bit true a * bit false b * bit false c +
      bit false a * bit true b * bit false c +
      bit false a * bit false b * bit true c := by
  cases a <;> cases b <;> cases c <;> norm_num [W, bit]

/-- A linear combination of the two slices of W that is a product on BC
must have zero coefficient on the first slice: its determinant is -x². -/
theorem slice (x y : ℂ) (v w : Bool → ℂ)
    (e : ∀ i j, x * W false i j + y * W true i j = v i * w j) : x = 0 := by
  have h₀ := e false true
  have h₁ := e true false
  have h₂ := e true true
  simp [W] at h₀ h₁ h₂
  have h : x * x = 0 := calc
    _ = (v false * w true) * (v true * w false) := congrArg₂ (· * ·) h₀ h₁
    _ = (v false * w false) * (v true * w true) := by ring
    _ = 0 := by rw [mul_eq_zero.mpr h₂, mul_zero]
  exact (mul_eq_zero.mp h).elim id id

/-- Subtracting the second product from one slice combination leaves
only the first product. -/
theorem second_zero (a b c d e f : Bool → ℂ)
    (h : ∀ i j k, W i j k = a i * b j * c k + d i * e j * f k) : d true = 0 := by
  apply slice (d true) (-d false) (fun j => (d true * a false - d false * a true) * b j) c
  intro i j
  rw [h, h]
  ring

theorem W_no_two (a b c d e f : Bool → ℂ) :
    ¬ ∀ i j k, W i j k = a i * b j * c k + d i * e j * f k := by
  intro h
  have hd := second_zero a b c d e f h
  have ha := second_zero d e f a b c (fun i j k => (h i j k).trans (add_comm _ _))
  have w := h true false false
  simp [W, hd, ha] at w

/-- The 1/4 scale already incorporates all four factors of 1/√2.
The X measurement is a computational-basis measurement after Hadamards. -/
theorem x_measurement (z : ℂ) (a b c : Bool) :
    (∑ i : Bool, ∑ j : Bool, ∑ k : Bool, ThreeTables.phaseState z i j k *
      ThreeSites.h a i * ThreeSites.h b j * ThreeSites.h c k) / 4 =
        if (a ^^ b ^^ c) then (1-z)/4 else (1+z)/4 := by
  cases a <;> cases b <;> cases c <;>
    simp [ThreeTables.phaseState, ThreeSites.shared, ThreeSites.h] <;> ring
end ATGNotes.ChapterOne
