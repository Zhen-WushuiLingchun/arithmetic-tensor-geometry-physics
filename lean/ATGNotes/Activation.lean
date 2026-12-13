module

public import ATGNotes.Swap
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Chapter 7. The three-colour antisymmetric amplitude, and its two-copy
contraction when the middle observer keeps equal colours coherently. -/
@[expose] public noncomputable section
namespace ATGNotes.Activation
open Matrix

abbrev Label := Fin 3
abbrev Pair := Label × Label

def single (x y z : ℂ) : Matrix Label Label ℂ :=
  !![0, -z, y; z, 0, -x; -y, x, 0]

theorem singular (x y z : ℂ) : (single x y z).det = 0 := by
  simp [single, Matrix.det_fin_three]
  ring

theorem at_most_two (x y z : ℂ) : (single x y z).rank ≤ 2 := by
  have h := (single x y z).rank_le_card_width
  have hne : (single x y z).rank ≠ Fintype.card Label := by
    intro hfull
    have hs := Matrix.mulVec_surjective_iff_rank_eq_card.mpr hfull
    rw [Matrix.mulVec_surjective_iff_isUnit, Matrix.isUnit_iff_isUnit_det, singular] at hs
    exact not_isUnit_zero hs
  simp only [Label, Fintype.card_fin] at h hne
  omega

theorem achieves_two : (single 0 0 1).rank = 2 := by
  let e : Fin 2 → Label := Fin.castSucc
  have det : ((single 0 0 1).submatrix e e).det ≠ 0 := by
    simp [Matrix.det_fin_two, single, e, Fin.castSucc]
  have lo := Matrix.rank_submatrix_le (single 0 0 1) e e
  rw [Matrix.rank_of_det_ne_zero det, Fintype.card_fin] at lo
  exact le_antisymm (at_most_two 0 0 1) lo

def slice (k : Label) : Matrix Label Label ℂ :=
  single (if k = 0 then 1 else 0) (if k = 1 then 1 else 0) (if k = 2 then 1 else 0)

def two : Matrix Pair Pair ℂ := Matrix.of fun p q =>
  ∑ k, slice k p.1 q.1 * slice k p.2 q.2

def J : Matrix Pair Pair ℂ := Matrix.of fun p q =>
  if p.1=p.2 ∧ q.1=q.2 then 1 else 0

abbrev S := Swap.flip Label

set_option maxHeartbeats 1000000 in
theorem contraction : two = J - S := by
  ext ⟨i,j⟩ ⟨k,l⟩
  fin_cases i <;> fin_cases j <;> fin_cases k <;> fin_cases l <;>
    norm_num [two, Fin.sum_univ_succ, slice, single, J, S, Swap.flip]

theorem swap_action (M : Matrix Pair Pair ℂ) (p q : Pair) : (S * M) p q = M p.swap q := by
  simp [Matrix.mul_apply, S, Swap.flip, ite_mul]

theorem swap_square : S * S = 1 := by
  ext p q
  rw [swap_action]
  simp [S, Swap.flip, Matrix.one_apply]

theorem swap_diag : S * J = J := by
  ext ⟨i,j⟩ q
  rw [swap_action]
  simp [J, eq_comm]

theorem diag_swap : J * S = J := by
  have h (k q : Pair) : k.swap = q ↔ k = q.swap := by
    simp [Prod.swap_eq_iff_eq_swap]
  ext p ⟨i,j⟩
  simp [Matrix.mul_apply, S, Swap.flip, mul_ite, h, J, eq_comm]

theorem diag_square : J * J = (3:ℂ) • J := by
  ext ⟨i,j⟩ ⟨k,l⟩
  by_cases hij : i = j <;> by_cases hkl : k = l <;>
    norm_num [J, Matrix.mul_apply, Fintype.sum_prod_type, Fin.sum_univ_succ, hij, hkl]

theorem inverse : two * (two - (1/2:ℂ) • J) = 1 := by
  rw [contraction, Matrix.mul_sub, Matrix.mul_smul, Matrix.sub_mul, Matrix.sub_mul,
      Matrix.mul_sub, Matrix.mul_sub, swap_square, swap_diag, diag_swap, diag_square]
  ext p q
  simp only [Matrix.smul_apply, Matrix.sub_apply, smul_eq_mul]
  ring

theorem all_nine : two.rank = 9 := by
  have h := Matrix.rank_mul_le_left two (two - (1/2:ℂ) • J)
  rw [inverse, Matrix.rank_one] at h
  simpa [Pair, Label] using le_antisymm two.rank_le_card_width h

theorem unsigned : (!![0, 1, 1; 1, 0, 1; 1, 1, 0] : Matrix Label Label ℂ).rank = 3 := by
  apply Matrix.rank_of_det_ne_zero
  norm_num [Matrix.det_fin_three]

theorem diagonal_readout :
    (4+8:ℝ)/(6^2*3) = 1/9 ∧ (4:ℝ)/12 = 1/3 ∧
      (1:ℝ)/3+8*(1/12) = 1 ∧ (1:ℝ)/9*(9/12) = 1/12 := by norm_num

theorem two_upper_bounds {x y a b : ℝ} (hx : x ≤ a) (hy : y ≤ b)
    (h : a+b ≤ x+y) : x = a ∧ y = b := by constructor <;> linarith

end ATGNotes.Activation
