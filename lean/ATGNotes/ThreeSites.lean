module

public import Mathlib.LinearAlgebra.Matrix.Rank
public import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.NormNum

@[expose] public noncomputable section

/-! Three-site distribution. The complex matrices use unnormalised entries
for rank and the physical factor 1/2 for the measured amplitudes. -/
namespace ATGNotes.ThreeSites

open Matrix

/-- The input in register order A, B₁, B₂, C. -/
def source (a u v c : Bool) : ℂ := if a = u ∧ v = c then 1/2 else 0

/-- Pull the output labels back through C's conditional bit flip
and B's CNOT, with B₂ measured to be r. -/
def corrected (r a b c : Bool) : ℂ := source a b (b ^^ r) (c ^^ r)

def shared (a b c : Bool) : ℂ := if a = b ∧ b = c then 1 else 0

theorem branch (r a b c : Bool) :
    corrected r a b c = (1/2 : ℂ) * shared a b c := by
  cases r <;> cases a <;> cases b <;> cases c <;> norm_num [corrected, source, shared]

theorem branch_mass (r : Bool) :
    ∑ a : Bool, ∑ b : Bool, ∑ c : Bool, Complex.normSq (corrected r a b c) = 1/2 := by
  simp only [branch, Fintype.sum_bool]
  norm_num [shared, Complex.normSq_apply, Complex.div_re, Complex.div_im]

/-- The unnormalised Hadamard matrix. -/
def h (a i : Bool) : ℂ := if a && i then -1 else 1

theorem parity_fourier (a b c : Bool) :
    (∑ i : Bool, h a i * h b i * h c i) =
      if (a ^^ b ^^ c) = false then 2 else 0 := by
  cases a <;> cases b <;> cases c <;> norm_num [Fintype.sum_bool, h]

/-- A full row rank witness in terms of selected columns. -/
theorem full_rows {ι κ : Type} [Fintype ι] [Fintype κ] [DecidableEq ι]
    (X : Matrix ι κ ℂ) (c : ι → κ)
    (w : X.submatrix id c = 1) : X.rank = Fintype.card ι := by
  apply le_antisymm X.rank_le_card_height
  have hw := X.rank_submatrix_le id c
  rwa [w, Matrix.rank_one] at hw

def chainB : Matrix (Bool × Bool) (Bool × Bool) ℂ :=
  Matrix.of fun uv ac => if ac.1 = uv.1 ∧ uv.2 = ac.2 then 1 else 0

theorem chainB_rank : chainB.rank = 4 := by
  have e : chainB = 1 := by
    ext ⟨u,v⟩ ⟨a,c⟩
    cases u <;> cases v <;> cases a <;> cases c <;> simp [chainB]
  simp [e]

def chainA : Matrix Bool (Bool × Bool × Bool) ℂ :=
  Matrix.of fun a uvc => if a = uvc.1 ∧ uvc.2.1 = uvc.2.2 then 1 else 0

theorem chainA_rank : chainA.rank = 2 := by
  have w : chainA.submatrix id (fun i => (i, false, false)) = 1 := by
    ext i j
    simp [chainA, Matrix.one_apply]
  simpa using full_rows chainA _ w

def copyCut (ι : Type) [DecidableEq ι] : Matrix ι (ι × ι) ℂ :=
  Matrix.of fun a bc => if a = bc.1 ∧ bc.1 = bc.2 then 1 else 0

theorem copy_rank (ι : Type) [Fintype ι] [DecidableEq ι] :
    (copyCut ι).rank = Fintype.card ι := by
  apply full_rows _ (fun j => (j, j))
  ext i j
  simp [copyCut, Matrix.one_apply]

def evenCut : Matrix Bool (Bool × Bool) ℂ :=
  Matrix.of fun a bc => if (a ^^ bc.1 ^^ bc.2) = false then 1 else 0

theorem even_rank : evenCut.rank = 2 := by
  have w : evenCut.submatrix id (fun i => (i, false)) = 1 := by
    ext i j
    cases i <;> cases j <;> simp [evenCut]
  simpa using full_rows evenCut _ w

/-- Across a bipartition the two local maps act by M ↦ L M Rᵀ. -/
theorem local_rank {a b c d : Type} [Fintype a] [Fintype b] [Fintype d]
    (L : Matrix c a ℂ) (M : Matrix a b ℂ) (R : Matrix d b ℂ) :
    (L * M * Rᵀ).rank ≤ M.rank :=
  (Matrix.rank_mul_le_left _ _).trans (Matrix.rank_mul_le_right _ _)

theorem no_reverse (L : Matrix (Bool × Bool) Bool ℂ)
    (S : Matrix (Bool × Bool) (Bool × Bool) ℂ) :
    L * copyCut Bool * Sᵀ ≠ chainB := by
  intro he
  have hi := local_rank L (copyCut Bool) S
  rw [he, chainB_rank, copy_rank] at hi
  norm_num at hi

end ATGNotes.ThreeSites
