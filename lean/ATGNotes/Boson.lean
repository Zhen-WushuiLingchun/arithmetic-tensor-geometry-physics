module

public import ATGNotes.Temperatures
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.Analysis.RCLike.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Positive top pole after the sign is removed, and coefficient checks
for the two weight-two fields in the rank-one Heisenberg model. -/
@[expose] public noncomputable section
namespace ATGNotes.Boson
open Matrix
open scoped ComplexOrder

theorem top_unit {m n : Type*} [Fintype n] [DecidableEq n] [Fintype m]
    (D : Matrix m n ℂ) : IsUnit (1 + Dᴴ * D) :=
  (Matrix.PosDef.one.add_posSemidef (posSemidef_conjTranspose_mul_self D)).isUnit

def diff (f : ℝ → ℝ) (s : ℝ) :=
  f (s+2) - 3*f (s+1) + 3*f s - f (s-1)

theorem stress (s q e : ℝ) :
    diff (fun k => k^3-k) s = 6 ∧ diff (fun k => k*(k+1)*q) s = 0 ∧
    diff (fun k => k*(k-1)*q) s = 0 ∧
    diff (fun k => 2*k*e+(k^3-k)/12) s = 1/2 := by
  unfold diff
  exact ⟨by ring, by ring, by ring, by ring⟩

abbrev Op := Matrix (Fin 4) (Fin 4) ℚ
def first : Op := !![6,0,0,3;0,12,-12,0;0,0,9,0;5,0,0,1/2]
def reverseOrder : Op := !![0,0,0,-12;0,6,3,0;0,5,17/2,0;0,0,0,0]
def full : Op := !![6,0,0,0;0,6,0,0;0,0,1/2,0;0,0,0,1/2]

def blockSwap (a : Op) : Op :=
  fun i j => a ⟨2*(i.val/2)+j.val%2,by omega⟩ ⟨2*(j.val/2)+i.val%2,by omega⟩

theorem two_cuts : first-blockSwap reverseOrder=full := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [blockSwap,first,reverseOrder,full]

theorem minors :
    first.det = -1296 ∧
    (reverseOrder.submatrix (Fin.castSucc : Fin 3 → Fin 4) Fin.succ).det = -432 ∧
    (∀ i, reverseOrder 3 i=0) := by
  refine ⟨?_,?_,?_⟩
  · rw [Matrix.det_succ_row_zero]
    norm_num [ Fin.sum_univ_three,
      Fin.sum_univ_four,Matrix.submatrix_apply,Matrix.det_fin_three,first,
      Fin.succAbove,Fin.predAbove]
  · norm_num [Matrix.det_fin_three, Matrix.submatrix_apply, reverseOrder]
  · intro i; fin_cases i <;> rfl

theorem discard {d n u : ℝ} (hd : 2 ≤ d) (hn : 0 < n)
    (h : (d-1)*d ≤ 2*n^2*u) :
    ∃ a, d ≤ 2*n*a ∧ a^2 ≤ u := by
  refine ⟨d/(2*n), (mul_div_cancel₀ _ (by positivity : (2:ℝ)*n≠0)).ge, ?_⟩
  rw [div_pow, div_le_iff₀ (by positivity)]
  nlinarith

end ATGNotes.Boson
