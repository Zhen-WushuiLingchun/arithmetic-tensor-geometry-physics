module

public import ATGNotes.Parameters
public import Mathlib.Algebra.MvPolynomial.PDeriv
public import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
public import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.Tactic.Ring

/-! General Jacobian certificate used at fixed scattering weight. Work in
characteristic zero, with only a square minor, and specialize at the last step.
The proof uses the chain rule on a hypothetical relation and induction on
degree. No smoothness or real approximation of the numerical constants enters. -/
@[expose] public noncomputable section
namespace ATGNotes.Jacobian
open MvPolynomial Matrix

variable {K I J : Type*} [Field K]

theorem lowers (i : I) (p : MvPolynomial I K) (hp : 0 < p.totalDegree) :
    (pderiv i p).totalDegree < p.totalDegree := by
  apply (Finset.sup_lt_iff hp).mpr
  intro m hm
  rw [mem_support_iff, coeff_pderiv] at hm
  have hs := le_totalDegree (p:=p)
    (mem_support_iff.mpr (left_ne_zero_of_mul hm))
  rw [Finsupp.sum_add_index' (by simp) (by simp), Finsupp.sum_single_index (by simp)] at hs
  exact hs

theorem constant_of_partials [CharZero K] (p : MvPolynomial I K)
    (hs : ∀ i, pderiv i p = 0) : p = C (p.coeff 0) := by
  classical
  ext m
  rw [coeff_C]
  by_cases h : m=0
  · simp [h]
  obtain ⟨i,hi⟩ := Finsupp.ne_iff.mp h
  have hc := coeff_pderiv (i:=i) p (m-Finsupp.single i 1)
  rw [hs i, Finsupp.sub_add_single_one_cancel hi] at hc
  rw [AddMonoidAlgebra.coeff_zero, Finsupp.zero_apply] at hc
  have hn : (↑((m - Finsupp.single i 1 : I →₀ ℕ) i) + 1 : K) ≠ 0 := by
    rw [← Nat.cast_add_one]
    exact Nat.cast_ne_zero.mpr (Nat.succ_ne_zero _)
  simpa [Ne.symm h] using (mul_eq_zero.mp hc.symm).resolve_right hn

variable [Fintype I]

theorem chain (P : I → MvPolynomial J K) (p : MvPolynomial I K) (j : J) :
    pderiv j (aeval P p) = ∑ i, aeval P (pderiv i p) * pderiv j (P i) := by
  classical
  induction p using MvPolynomial.induction_on with
  | C a => simp [algebraMap_eq]
  | add p q hp hq => simp only [map_add, hp, hq, add_mul, Finset.sum_add_distrib]
  | mul_X p n hp =>
    simp only [map_mul, aeval_X, pderiv_mul, map_add, hp, add_mul, Finset.sum_add_distrib,
      Finset.sum_mul, pderiv_X, Pi.single_apply, apply_ite (aeval P), map_zero, map_one]
    congr 1
    · apply Finset.sum_congr rfl
      intro i _
      ring
    · simp [mul_ite, ite_mul]

def minor (P : I → MvPolynomial J K) (col : I → J) :
    Matrix I I (MvPolynomial J K) := Matrix.of fun i k => pderiv (col k) (P i)

variable [DecidableEq I] {P : I → MvPolynomial J K} {col : I → J}

theorem relation_step (hd : (minor P col).det ≠ 0) (p : MvPolynomial I K)
    (hp : aeval P p = 0) (i : I) : aeval P (pderiv i p) = 0 := by
  let v := fun k => aeval P (pderiv k p)
  have hz : v ᵥ* minor P col = 0 := by
    funext j
    change (∑ k, aeval P (pderiv k p) * pderiv (col j) (P k)) = 0
    rw [← chain, hp, map_zero]
  have hv : v = 0 := by
    by_contra hn
    exact hd (Matrix.exists_vecMul_eq_zero_iff.mp ⟨v, hn, hz⟩)
  exact congrFun hv i

theorem independent [CharZero K] (hd : (minor P col).det ≠ 0) :
    AlgebraicIndependent K P := by
  rw [algebraicIndependent_iff]
  intro p hp
  induction p using WellFounded.induction (measure (totalDegree (σ:=I) (R:=K))).wf with
  | h p ih =>
    have hq : p = C (p.coeff 0) := by
      rcases Nat.eq_zero_or_pos p.totalDegree with he|he
      · exact totalDegree_eq_zero_iff_eq_C.mp he
      apply constant_of_partials
      exact fun i => ih _ (lowers i p he) (relation_step hd p hp i)
    rw [hq, aeval_C, algebraMap_eq] at hp
    have hz : p.coeff 0 = 0 := MvPolynomial.C_injective J K (by simpa only [map_zero] using hp)
    exact hq.trans (by rw [hz, map_zero])

theorem evaluate [CharZero K] {L : Type*} [Field L] [Algebra K L] {z : J → L}
    (h : AlgebraicIndependent K z) (t : J → K)
    (hd : ((aeval t).mapMatrix (minor P col)).det ≠ 0) :
    AlgebraicIndependent K fun i => aeval z (P i) := by
  have hn : (minor P col).det ≠ 0 := by
    rw [← AlgHom.map_det] at hd
    exact fun hh => hd (by rw [hh, map_zero])
  exact (independent hn).map' (algebraicIndependent_iff_injective_aeval.mp h)

end ATGNotes.Jacobian
