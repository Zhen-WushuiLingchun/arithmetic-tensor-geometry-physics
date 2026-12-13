module

public import ATGNotes.Swap
public import Mathlib.Data.Matrix.ColumnRowPartitioned
public import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Chapter 6. Rank of the approximate 2 by 4 protocol for all nonzero
parameters. The matrix identities work for any involution and crossing weight.
The square compression below takes triangular bases as input. -/
@[expose] public noncomputable section
namespace ATGNotes.Border
open Matrix

section Swap
variable {ι : Type} [LinearOrder ι] [Fintype ι]

theorem involution (ι : Type) [LinearOrder ι] [Fintype ι] :
    Swap.flip ι * Swap.flip ι = 1 := by
  ext i j
  rw [Matrix.mul_apply, Finset.sum_eq_single (i.swap)]
  · simp [Swap.flip, Matrix.one_apply]
  · intro k _ hk
    rw [show Swap.flip ι i k = 0 from ite_eq_right (Ne.symm hk), zero_mul]
  · simp

end Swap

section Approx
variable {ι : Type} [Fintype ι] [DecidableEq ι]

def err (S : Matrix ι ι ℂ) (t c : ℂ) := (-t⁻¹) • ((1 - c • S) * S)
def first (S : Matrix ι ι ℂ) (t c : ℂ) :=
  fromBlocks (1-c • S) (err S t c) ((-t) • S) 1
def second (S : Matrix ι ι ℂ) (t c : ℂ) :=
  fromBlocks (c • S) (0 : Matrix ι ι ℂ) (t • S) (0 : Matrix ι ι ℂ)

theorem exact_sum (S : Matrix ι ι ℂ) (t c : ℂ) :
    first S t c + second S t c = fromBlocks 1 (err S t c) 0 1 := by
  simp [first, second, fromBlocks_add]

theorem factor {S : Matrix ι ι ℂ} (hs : S*S=1) {t : ℂ} (ht : t ≠ 0) (c : ℂ) :
    first S t c =
      fromRows (err S t c) 1 * fromCols ((-t) • S) 1 := by
  rw [fromRows_mul_fromCols]
  have key : err S t c * ((-t) • S) = 1 - c • S := by
    rw [err, Matrix.smul_mul, Matrix.mul_smul, smul_smul, Matrix.mul_assoc,
      hs, Matrix.mul_one, neg_mul_neg, inv_mul_cancel₀ ht, one_smul]
  simp only [first, key, Matrix.one_mul, Matrix.mul_one]

theorem rank_first {S : Matrix ι ι ℂ} (hs : S*S=1) {t : ℂ} (ht : t ≠ 0) (c : ℂ) :
    (first S t c).rank = Fintype.card ι := by
  apply le_antisymm
  · rw [factor hs ht]
    exact (rank_mul_le_left _ _).trans (rank_le_card_width _)
  · have h : (first S t c).submatrix Sum.inr Sum.inr = (1 : Matrix ι ι ℂ) := by
      ext
      rfl
    have k := Matrix.rank_submatrix_le (first S t c) Sum.inr Sum.inr
    rwa [h, Matrix.rank_one] at k

theorem rank_24 {t : ℂ} (ht : t ≠ 0) (c : ℂ) :
    (first (Swap.flip (Fin 2)) t c).rank = 4 := by
  rw [rank_first (involution _) ht]
  decide

theorem original_error {S : Matrix ι ι ℂ} (hs : S*S=1) (t : ℂ) :
    err S t 1 = t⁻¹ • (1 - S) := by
  rw [err, one_smul, Matrix.sub_mul, Matrix.one_mul, hs, neg_smul, ← smul_neg, neg_sub]

end Approx

/-- If the two coefficient matrices are upper and lower triangular in their
respective orthonormal coordinates, the strict lower cells have zero compression.
The second hypothesis is on G itself, and hence upper triangularity on G*. -/
theorem compressed {ι : Type} [LinearOrder ι] (B G : Matrix ι ι ℂ)
    (hb : ∀ i j, j < i → B i j = 0) (hg : ∀ i j, i < j → G i j = 0)
    (a b c d : ι) (h : b < a) (k : d < c) : B a d * G b c = 0 := by
  rcases lt_or_ge d a with e|e
  · rw [hb a d e, zero_mul]
  · rw [hg b c (lt_trans (lt_of_lt_of_le h e) k), mul_zero]

/-- An arrow on a selected pair can be cancelled with one rank-one term. -/
theorem two_cells {t : ℂ} (ht : t ≠ 0) :
    !![(1:ℂ), -t; -t⁻¹, 1] =
      (Matrix.of fun (i : Fin 2) (_ : Fin 1) => (![1, -t⁻¹] : Fin 2 → ℂ) i) *
      (Matrix.of fun (_ : Fin 1) (j : Fin 2) => (![1, -t] : Fin 2 → ℂ) j) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, ht]

end ATGNotes.Border
