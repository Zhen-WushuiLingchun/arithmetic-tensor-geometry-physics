module

public import ATGNotes.ThreeSites
public import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-! The finite swap experiment in Chapter 6. An explicit factorization
through one label per unordered pair and a matching identity minor. -/
@[expose] public noncomputable section
namespace ATGNotes.Swap
open Matrix

variable {ι : Type} [LinearOrder ι]

abbrev Edge (ι : Type) [LinearOrder ι] := {p : ι × ι // p.1 < p.2}

def flip (ι : Type) [LinearOrder ι] : Matrix (ι × ι) (ι × ι) ℂ :=
  Matrix.of fun p q => if p.swap = q then 1 else 0

def residual (ι : Type) [LinearOrder ι] := (1 : Matrix (ι × ι) (ι × ι) ℂ) - flip ι

theorem other_cut (a b c d : ι) :
    flip ι (a,b) (c,d) = (if a=d then 1 else 0) * (if b=c then 1 else 0) := by
  by_cases h : a = d <;> by_cases k : b = c <;> simp [flip, h, k]

theorem swap_row (p q : ι × ι) :
    residual ι p.swap q = -residual ι p q := by
  simp [residual, Matrix.one_apply, flip]

theorem id_minor :
    (residual ι).submatrix (fun k : Edge ι => k.val) (fun k : Edge ι => k.val) = 1 := by
  ext i j
  have ne : i.val.swap ≠ j.val := by
    intro h
    have hj := j.property
    rw [← h] at hj
    exact (not_lt_of_gt i.property) hj
  simp [residual, flip, Matrix.one_apply, ne, Subtype.val_inj]

variable [Fintype ι]

def factor (ι : Type) [LinearOrder ι] : Matrix (ι × ι) (Edge ι) ℂ :=
  (residual ι).submatrix id (fun k : Edge ι => k.val)

def partner (ι : Type) [LinearOrder ι] : Matrix (Edge ι) (ι × ι) ℂ :=
  (residual ι).submatrix (fun k : Edge ι => k.val) id

theorem factor_lt (p : Edge ι) (q : ι × ι) :
    (factor ι * partner ι) p.val q = residual ι p.val q := by
  have h (i : Edge ι) : factor ι p.val i = (1 : Matrix (Edge ι) (Edge ι) ℂ) p i :=
    congrArg (fun M => M p i) (id_minor (ι := ι))
  simp [Matrix.mul_apply, h, Matrix.one_apply, ite_mul, partner]

theorem factorization (ι : Type) [LinearOrder ι] [Fintype ι] :
    residual ι = factor ι * partner ι := by
  ext ⟨i,j⟩ q
  rcases lt_trichotomy i j with h|h|h
  · exact (factor_lt ⟨(i,j),h⟩ q).symm
  · subst j
    simp [Matrix.mul_apply, factor, residual, Matrix.one_apply, flip]
  · have f (k : Edge ι) : factor ι (i,j) k = -factor ι (j,i) k := swap_row (j,i) k.val
    have r := factor_lt (ι := ι) ⟨(j,i),h⟩ q
    change (factor ι * partner ι) (j,i) q = _ at r
    rw [Matrix.mul_apply] at r
    rw [Matrix.mul_apply]
    simp_rw [f, neg_mul, Finset.sum_neg_distrib, r]
    exact swap_row (j,i) q

theorem rank_residual (ι : Type) [LinearOrder ι] [Fintype ι] :
    (residual ι).rank = (Fintype.card ι).choose 2 := by
  have hc : Fintype.card (Edge ι) = (Fintype.card ι).choose 2 := by
    rw [Fintype.card_subtype, Fintype.card_product_filter_lt]
  rw [← hc]
  apply le_antisymm
  · rw [factorization]
    exact (Matrix.rank_mul_le_left _ _).trans (Matrix.rank_le_card_width _)
  · have h := (residual ι).rank_submatrix_le (fun k : Edge ι => k.val) (fun k : Edge ι => k.val)
    rwa [id_minor, Matrix.rank_one] at h

theorem three : (residual (Fin 3)).rank = 3 := by
  rw [rank_residual, Fintype.card_fin]
  decide

end ATGNotes.Swap
