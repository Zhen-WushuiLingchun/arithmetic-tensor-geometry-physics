module

public import ATGNotes.ThreeSites
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A matrix built from disjoint rectangles. Unused rows and columns
are tagged with none. The field of amplitudes here is ℂ. -/
@[expose] public noncomputable section

namespace ATGNotes.BlockRank
open Matrix

variable {I J K : Type} [Fintype I] [Fintype J] [Fintype K] [DecidableEq K]

def block (u : I → Option K) (v : J → Option K) : Matrix I J ℂ :=
  Matrix.of fun i j => match u i with
    | none => 0
    | some k => if v j = some k then 1 else 0

def rows (u : I → Option K) : Matrix I K ℂ :=
  Matrix.of fun i k => if u i = some k then 1 else 0

omit [Fintype I] [Fintype J] in
theorem factor (u : I → Option K) (v : J → Option K) :
    block u v = rows u * (rows v)ᵀ := by
  ext i j
  cases hu : u i with
  | none => simp [block, rows, Matrix.mul_apply, hu]
  | some k =>
    rw [Matrix.mul_apply, Finset.sum_eq_single k]
    · simp [block, rows, hu]
    · intro x _ hx
      simp [rows, hu, Ne.symm hx]
    · simp

omit [Fintype I] in
theorem rank_blocks (u : I → Option K) (v : J → Option K)
    (a : K → I) (b : K → J)
    (hu : ∀ k, u (a k) = some k) (hv : ∀ k, v (b k) = some k) :
    (block u v).rank = Fintype.card K := by
  apply le_antisymm
  · rw [factor]
    exact (Matrix.rank_mul_le_left _ _).trans (Matrix.rank_le_card_width _)
  · have h : (block u v).submatrix a b = 1 := by
      ext i j
      simp [block, hu, hv, Matrix.one_apply, eq_comm]
    have h' := (block u v).rank_submatrix_le a b
    rwa [h, Matrix.rank_one] at h'

/-- A rectangular relation factors through row-neighbourhoods. This is
the combinatorial content of the subgroup condition on a bipartition. -/
def Rectangular (R : I → J → Prop) : Prop :=
  ∀ i i' j j', R i j → R i' j → R i' j' → R i j'

/-- The three occupied corners force the fourth by taking x-y+z. -/
theorem subgroup_rectangular {A B : Type} [AddCommGroup A] [AddCommGroup B]
    (C : AddSubgroup (A × B)) : Rectangular (fun a b => (a,b) ∈ C) := by
  intro a a' b b' h₁ h₂ h₃
  have h := C.add_mem (C.sub_mem h₁ h₂) h₃
  have e : (a,b) - (a',b) + (a',b') = (a,b') := by
    ext <;> simp
  rwa [e] at h

/-- The two summands of the direct sum have distinct local tags.
A,C use 0,1 for the data in one arm and 2 for the unused leg in
the other arm. B has a separate two-dimensional block per arm. -/
def armSum (a : Fin 3) (b : Fin 4) (c : Fin 3) : ℂ :=
  if (a.val < 2 ∧ b.val = a.val ∧ c.val = 2) ∨
     (a.val = 2 ∧ b.val = c.val + 2 ∧ c.val < 2) then 1 else 0

def leftCut : Matrix (Fin 3) (Fin 4 × Fin 3) ℂ :=
  Matrix.of fun a bc => armSum a bc.1 bc.2
def rightCut : Matrix (Fin 3) (Fin 4 × Fin 3) ℂ :=
  Matrix.of fun c ba => armSum ba.2 ba.1 c

theorem left_rank : leftCut.rank = 3 := by
  let pick : Fin 3 → Fin 4 × Fin 3 := ![(0,2), (1,2), (2,0)]
  have h : leftCut.submatrix id pick = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [leftCut, armSum, pick, Matrix.one_apply]
  simpa using ThreeSites.full_rows leftCut pick h

theorem right_rank : rightCut.rank = 3 := by
  let pick : Fin 3 → Fin 4 × Fin 3 := ![(2,2), (3,2), (0,0)]
  have h : rightCut.submatrix id pick = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [rightCut, armSum, pick, Matrix.one_apply]
  simpa using ThreeSites.full_rows rightCut pick h

theorem log_gap : (3 : ℝ) < 2 * (Real.log 3 / Real.log 2) := by
  have h := Real.log_lt_log (by norm_num : (0:ℝ) < 2^3) (by norm_num : (2:ℝ)^3 < 3^2)
  rw [Real.log_pow, Real.log_pow] at h
  rw [← mul_div_assoc, lt_div_iff₀ (Real.log_pos (by norm_num : (1:ℝ) < 2))]
  exact_mod_cast h

theorem range_three (u v w : ℝ) (h : u ≤ v) (k : v ≤ w) :
    |u-v| + |v-w| + |w-u| = 2 * (w-u) := by
  rw [abs_of_nonpos (sub_nonpos.mpr h), abs_of_nonpos (sub_nonpos.mpr k),
    abs_of_nonneg (sub_nonneg.mpr (h.trans k))]
  ring

end ATGNotes.BlockRank
