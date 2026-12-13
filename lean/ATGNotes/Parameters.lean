module

public import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
public import Mathlib.Combinatorics.Matroid.Rank.ENat
public import Mathlib.LinearAlgebra.Matrix.Rank

/-! Counting exact readings. The input is always an explicit independence
hypothesis. No statement here asserts independence of zeta values.
The equal-cardinality direction rules out exceptional dependencies
between *any* of the parameters, including locations and residues. -/
@[expose] public noncomputable section
namespace ATGNotes.Parameters
open Set Algebra AlgebraicIndependent

variable {K L : Type*} [Field K] [Field L] [Algebra K L]
variable {D N : Type*} [Fintype D] [Fintype N] {m : D → L} {p : N → L}

omit [Fintype N] in
theorem rank_bound (h : AlgebraicIndependent K m)
    (hc : ∀ d, m d ∈ (matroid K L).closure (range p)) :
    ↑(Fintype.card D) ≤ (matroid K L).eRk (range p) := by
  have hi : (matroid K L).Indep (range m) := matroid_indep_iff.mpr h.to_subtype_range
  have hs : range m ⊆ (matroid K L).closure (range p) := by
    rintro _ ⟨d, rfl⟩
    exact hc d
  have ht := (matroid K L).eRk_mono hs
  rwa [hi.eRk_eq_encard, h.injective.encard_range, ENat.card_eq_coe_fintype_card,
    Matroid.eRk_closure_eq] at ht

omit [Field L] in
theorem size_le (p : N → L) : (range p).encard ≤ ↑(Fintype.card N) := by
  rw [← image_univ]
  simpa only [encard_univ, ENat.card_eq_coe_fintype_card] using encard_image_le p univ

theorem parameter_count (h : AlgebraicIndependent K m)
    (hc : ∀ d, m d ∈ (matroid K L).closure (range p)) :
    Fintype.card D ≤ Fintype.card N := by
  have hh := (rank_bound h hc).trans (((matroid K L).eRk_le_encard _).trans (size_le p))
  exact_mod_cast hh

theorem equality_case (h : AlgebraicIndependent K m)
    (hc : ∀ d, m d ∈ (matroid K L).closure (range p)) (e : Fintype.card D = Fintype.card N) :
    AlgebraicIndependent K p := by
  have lower := rank_bound h hc
  rw [e] at lower
  have both := (matroid K L).eRk_le_encard (range p)
  have hi := (Matroid.indep_iff_eRk_eq_encard_of_finite (finite_range p)).mpr
    (both.antisymm ((size_le p).trans lower))
  have eq := (size_le p).antisymm (lower.trans both)
  have inj : Function.Injective p := by
    refine fun i j hij => ((Nat.bijective_iff_surjective_and_card (rangeFactorization p)).mpr
      ⟨rangeFactorization_surjective, ?_⟩).injective (Subtype.ext hij)
    change ENat.card (range p) = _ at eq
    rw [ENat.card_eq_coe_natCard, ← Nat.card_eq_fintype_card] at eq
    exact_mod_cast eq.symm
  exact .of_subtype_range inj (matroid_indep_iff.mp hi)

omit [Fintype N] in
theorem algebraic_reading (x : L) (h : x ∈ adjoin K (range p)) :
    x ∈ (matroid K L).closure (range p) := by
  rw [matroid_closure_eq, SetLike.mem_coe, Subalgebra.mem_algebraicClosure]
  exact isAlgebraic_algebraMap (⟨x, h⟩ : adjoin K (range p))

theorem linear_count (h : LinearIndependent K m) (w : N → L)
    (hc : ∀ d, m d ∈ Submodule.span K (range w)) : Fintype.card D ≤ Fintype.card N := by
  have hs : Submodule.span K (range m) ≤ Submodule.span K (range w) :=
    Submodule.span_le.mpr (by rintro _ ⟨i,rfl⟩; exact hc i)
  have := Module.Finite.span_of_finite K (finite_range w)
  rw [← finrank_span_eq_card h]
  exact (Submodule.finrank_mono hs).trans (finrank_range_le_card w)

end ATGNotes.Parameters
