module

public import ATGNotes.Exterior
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Chapter 7. Low modes of :ψ∂ψ: on the state {0,1}. Fixed finite Fock space.
The statements about intermediate energy are separate from the infinite field identity. -/
@[expose] public noncomputable section
namespace ATGNotes.Shell
open ATGNotes.Exterior Matrix

abbrev Occ := Finset (Fin 4)
abbrev Op := Matrix Occ Occ ℂ
abbrev c (i : Fin 4) : Op := create i
abbrev a (i : Fin 4) : Op := destroy i

def pair : Occ := {0,1}
def amp (t : Occ) (B : Occ) : ℂ := if B = t then 1 else 0

def raise2 : Op := c 0 * c 1 - (3:ℂ) • (c 2 * a 0) - (5:ℂ) • (c 3 * a 1)
def raise1 : Op := -((2:ℂ) • (c 1 * a 0)) - (4:ℂ) • (c 2 * a 1) - (6:ℂ) • (c 3 * a 2)
def same : Op := -(c 0 * a 0) - (3:ℂ) • (c 1 * a 1) - (5:ℂ) • (c 2 * a 2)
  - (7:ℂ) • (c 3 * a 3)
def lower1 : Op := -((2:ℂ) • (c 0 * a 1)) - (4:ℂ) • (c 1 * a 2) - (6:ℂ) • (c 2 * a 3)
def lower2 : Op := -(a 0 * a 1) - (3:ℂ) • (c 0 * a 2) - (5:ℂ) • (c 1 * a 3)

theorem erase_last : ({0,1} : Occ).erase 1 = {0} := by decide
theorem sort21 : ({2,1} : Occ) = {1,2} := by decide
theorem sort30 : ({3,0} : Occ) = {0,3} := by decide
theorem sort20 : ({2,0} : Occ) = {0,2} := by decide
theorem sort10 : ({1,0} : Occ) = {0,1} := by decide

theorem up_two (B : Occ) :
    raise2 B pair = 3 * amp {1,2} B - 5 * amp {0,3} B := by
  simp only [raise2, c, a, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, after_create, after_destroy]
  norm_num [pair, amp, create, fermionSign, Finset.filter_insert,
    Finset.erase_insert, Finset.filter_singleton, erase_last, sort21, sort30, sort20, sort10]
  split_ifs <;> norm_num

theorem up_one (B : Occ) : raise1 B pair = -4 * amp {0,2} B := by
  simp only [raise1, c, a, Matrix.neg_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, after_destroy]
  norm_num [pair, amp, create, fermionSign, Finset.filter_insert,
    Finset.erase_insert, Finset.filter_singleton, erase_last, sort21, sort30, sort20, sort10]

theorem no_shift (B : Occ) : same B pair = -4 * amp pair B := by
  simp only [same, c, a, Matrix.neg_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, after_destroy]
  norm_num [pair, amp, create, fermionSign, Finset.filter_insert,
    Finset.erase_insert, Finset.filter_singleton, erase_last, sort21, sort30, sort20, sort10]
  by_cases heq : B = ({0,1} : Occ) <;> simp [heq]
  norm_num

theorem down_one (B : Occ) : lower1 B pair = 0 := by
  simp only [lower1, c, a, Matrix.neg_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, after_destroy]
  norm_num [pair, create, fermionSign, Finset.filter_insert, Finset.erase_insert]

theorem down_two (B : Occ) : lower2 B pair = amp ∅ B := by
  simp only [lower2, c, a, Matrix.neg_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, after_destroy]
  norm_num [pair, amp, destroy, fermionSign, Finset.filter_insert,
    Finset.erase_insert, Finset.filter_singleton, erase_last]

def weight (M : Op) : ℂ := ∑ B : Occ, M B pair * M B pair

theorem amplitudes :
    weight raise2 = 34 ∧ weight raise1 = 16 ∧ weight same = 16 ∧
    weight lower1 = 0 ∧ weight lower2 = 1 := by
  have h : ({1,2} : Occ) ≠ {0,3} := by decide
  norm_num [weight, up_two, up_one, no_shift, down_one, down_two, amp, sub_mul, mul_sub,
    mul_ite, ite_mul, Finset.sum_sub_distrib, h, Ne.symm h]

theorem two_orders :
    let p := weight raise2 - 3 * weight raise1 + 3 * weight same - weight lower1
    let q := weight lower2 - 3 * weight lower1 + 3 * weight same - weight raise1
    p = 34 ∧ q = 33 ∧ p-q = 1 := by
  obtain ⟨a,b,c,d,e⟩ := amplitudes
  norm_num [a,b,c,d,e]

theorem cutoffs {E H h h' s j b : ℤ} (hb : b ≤ E) (hh : h ≤ H) (hk : h' ≤ H)
    (hj : 0 ≤ j) (hl : j ≤ h+h'-1) :
    b+h'+s-j ≤ E+H+s ∧ b-h'-s+j ≤ E+H-s-1 := by omega

theorem exact_modes (E H s j g : ℤ) :
    (g = E+H+s-j ↔ j = E+H+s-g) ∧
    (g = E-H-s+j ↔ j = g-E+H+s) := by omega

/-- Two functions supported on one common allowed mode can be summed independently. -/
theorem collapse (S : Finset ℤ) (u : ℤ) (f g : ℤ → ℤ)
    (hf : ∀ j ∈ S, j ≠ u → f j = 0) (hg : ∀ j ∈ S, j ≠ u → g j = 0) :
    (∑ j ∈ S, f j)*(∑ j ∈ S, g j) = ∑ j ∈ S, f j * g j := by
  by_cases h : u ∈ S
  · rw [Finset.sum_eq_single_of_mem u h hf, Finset.sum_eq_single_of_mem u h hg,
        Finset.sum_eq_single_of_mem u h]
    intro j hj ne
    simp [hf j hj ne]
  · have h' (j) (hj : j ∈ S) : f j = 0 := hf j hj (fun e => h (e ▸ hj))
    rw [Finset.sum_eq_zero h', zero_mul, Finset.sum_eq_zero]
    intro j hj
    simp [h' j hj]

theorem signed_inverse :
    (!![1, 2; -2, -5] : Matrix (Fin 2) (Fin 2) ℤ) *
          !![5, 2; -2, -1] = 1 := by decide

/-- The integer left inverse at H = 4 uses two lower levels. -/
theorem shell_four :
    (!![3,3,1,0; 1,1,0,1] : Matrix (Fin 2) (Fin 4) ℤ) *
      !![3,1; -9,-3; 19,6; 6,3] = 1 ∧
      (!![19,6; 6,3] : Matrix (Fin 2) (Fin 2) ℤ).det = 21 := by
  constructor
  · decide
  · norm_num [Matrix.det_fin_two]

end ATGNotes.Shell
