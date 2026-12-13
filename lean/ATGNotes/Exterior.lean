module

public import ATGNotes.ThreeSites
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Occupation-basis matrices.  Columns are incoming occupations.
The equality is on the whole Fock space. No truncation or CAR axiom is used. -/
@[expose] public noncomputable section
namespace ATGNotes.Exterior
open Matrix
variable {ι : Type} [LinearOrder ι]

def fermionSign (i : ι) (A : Finset ι) : ℂ :=
  (-1 : ℂ) ^ (A.filter (· < i)).card

theorem sign_twice (i : ι) (A : Finset ι) :
    fermionSign i A * fermionSign i A = 1 := by
  unfold fermionSign
  rw [← mul_pow]
  simp

theorem sign_insert (i j : ι) (A : Finset ι) (hj : j ∉ A) :
    fermionSign i (insert j A) =
      if j < i then -fermionSign i A else fermionSign i A := by
  have h : j ∉ A.filter (· < i) := by simp [hj]
  by_cases hji : j < i
  · simp [fermionSign, Finset.filter_insert, hji, h, pow_succ]
  · simp [fermionSign, Finset.filter_insert, hji]

theorem sign_erase_self (i : ι) (A : Finset ι) (hi : i ∈ A) :
    fermionSign i (A.erase i) = fermionSign i A := by
  simpa [Finset.insert_erase hi] using
    (sign_insert i i (A.erase i) (Finset.notMem_erase i A)).symm

def create (i : ι) : Matrix (Finset ι) (Finset ι) ℂ :=
  Matrix.of fun B A =>
    if i ∈ A then 0 else if B = insert i A then fermionSign i A else 0

def destroy (j : ι) : Matrix (Finset ι) (Finset ι) ℂ :=
  Matrix.of fun B A =>
    if j ∈ A then (if B = A.erase j then fermionSign j A else 0) else 0

variable [Fintype ι]

theorem after_create (M : Matrix (Finset ι) (Finset ι) ℂ)
    (i : ι) (B A : Finset ι) :
    (M * create i) B A =
      if i ∈ A then 0 else M B (insert i A) * fermionSign i A := by
  by_cases hi : i ∈ A <;> simp [Matrix.mul_apply, create, hi, mul_ite]

theorem after_destroy (M : Matrix (Finset ι) (Finset ι) ℂ)
    (j : ι) (B A : Finset ι) :
    (M * destroy j) B A =
      if j ∈ A then M B (A.erase j) * fermionSign j A else 0 := by
  by_cases hj : j ∈ A <;> simp [Matrix.mul_apply, destroy, hj, mul_ite]

theorem car_diag (i : ι) : destroy i * create i + create i * destroy i = 1 := by
  ext B A
  rw [Matrix.add_apply, after_create, after_destroy, Matrix.one_apply]
  by_cases hi : i ∈ A
  · simp [hi, create, Finset.insert_erase hi, sign_erase_self i A hi,
      ite_mul, sign_twice]
  · simp [hi, destroy, Finset.erase_insert hi, sign_insert i i A hi,
      ite_mul, sign_twice]

omit [Fintype ι] in
theorem off_sign (i j : ι) (h : i ≠ j) (A : Finset ι) (hi : i ∉ A)
    (hj : j ∈ A) :
    fermionSign j (insert i A) * fermionSign i A +
    fermionSign i (A.erase j) * fermionSign j A = 0 := by
  have hi' := sign_insert i j (A.erase j) (Finset.notMem_erase j A)
  rw [Finset.insert_erase hj] at hi'
  rw [sign_insert j i A hi, hi']
  rcases lt_or_gt_of_ne h with hlt | hgt
  · rw [ite_eq_left hlt, ite_eq_right (not_lt.mpr hlt.le)]
    ring
  · rw [ite_eq_right (not_lt.mpr hgt.le), ite_eq_left hgt]
    ring

theorem car_off (i j : ι) (h : i ≠ j) :
    destroy j * create i + create i * destroy j = 0 := by
  ext B A
  rw [Matrix.add_apply, after_create, after_destroy, Matrix.zero_apply]
  by_cases hi : i ∈ A
  · simp [hi, create, h]
  by_cases hj : j ∈ A
  · have he : (insert i A).erase j = insert i (A.erase j) := by
      ext k
      by_cases hk : k = i <;> simp [hk, h]
    by_cases hb : B = insert i (A.erase j)
    · simpa [hi, hj, h, create, destroy, he, hb] using off_sign i j h A hi hj
    · simp [hi, hj, h, create, destroy, he, hb]
  · simp [hi, hj, destroy, h.symm]

/-- Formula (CAR) for any finite linearly ordered set of modes. -/
theorem car (i j : ι) :
    destroy j * create i + create i * destroy j =
      if i = j then 1 else 0 := by
  split
  · subst j
    exact car_diag i
  · apply car_off
    assumption

theorem opposite_paths :
    (destroy (1 : Fin 3) * create (0 : Fin 3)) ({0} : Finset (Fin 3)) {1} = -1 ∧
    (create (0 : Fin 3) * destroy (1 : Fin 3)) ({0} : Finset (Fin 3)) {1} = 1 := by
  rw [after_create, after_destroy]
  norm_num [create, destroy, fermionSign, Finset.filter_insert,
    Finset.erase_insert, Finset.filter_singleton]
  decide

end ATGNotes.Exterior
