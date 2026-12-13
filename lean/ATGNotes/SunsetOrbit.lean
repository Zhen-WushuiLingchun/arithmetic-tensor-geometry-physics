module

public import ATGNotes.ZetaInterface
public import Mathlib.Algebra.MvPolynomial.Funext
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-! Research note only. We check the algebra of a rank-three extension.
The existence of the arithmetic motion, its action on auxiliary systems,
and the external period-orbit theorem are NOT derived in this file. -/
@[expose] public noncomputable section
namespace ATGNotes.SunsetOrbit
open Matrix MvPolynomial

abbrev V := Fin 2 → ℂ
abbrev Mat := Matrix (Fin 2) (Fin 2) ℂ

/-- One turn increment and a second finite difference in the Frobenius basis. -/
def increment (L b : ℂ) : Mat := !![b*L-3*L^2,-6*L;-6*L^2,0]

theorem wronskian (L b P : ℂ) (B : Mat) (h : P*B.det = -1) :
    P*(increment L b * B).det = 36*L^3 := by
  rw [det_mul,show (increment L b).det = -36*L^3 by
    simp [increment,det_fin_two]; ring]
  linear_combination (-36*L^3)*h

theorem two_columns (L b P : ℂ) (B : Mat) (h : P*B.det = -1)
    (hL : L ≠ 0) : (increment L b * B).det ≠ 0 := by
  have hw := wronskian L b P B h
  intro h0
  rw [h0,mul_zero] at hw
  exact (show (36:ℂ)*L^3 ≠ 0 by exact mul_ne_zero (by norm_num) (pow_ne_zero _ hL)) hw.symm

def shear (N : V →ₗ[ℂ] V) (a x : V) : V := x+N x+a
def dilation (b x : V) : V := x+x+b

/-- This is g u = translate (a-Nb) u g, without writing any inverses. -/
theorem commutator (N : V →ₗ[ℂ] V) (a b x : V) :
    dilation b (shear N a x) = shear N a (dilation b x) + (a-N b) := by
  simp only [dilation,shear,map_add]
  abel

theorem nonzero (N : V →ₗ[ℂ] V) (a b : V) (hn : ∀ x, N (N x) = 0)
    (ha : N a ≠ 0) : a-N b ≠ 0 := by
  intro h
  exact ha ((congrArg N (sub_eq_zero.mp h)).trans (hn b))

theorem second_increment (N : V →ₗ[ℂ] V) (a x : V) (hn : ∀ x, N (N x) = 0) :
    shear N a (shear N a x) - (shear N a x + shear N a x) + x = N a := by
  simp only [shear,map_add,hn]
  abel

/-- Tame rescaling of a unipotent generator cannot kill the quadratic term. -/
theorem rescale (N : V →ₗ[ℂ] V) (a : V) (hn : ∀ x, N (N x) = 0)
    (ha : N a ≠ 0) (c : ℂ) (hc : c ≠ 0) :
    c • N (c • a + (c*(c-1)/2) • N a) ≠ 0 := by
  simp only [map_add, map_smul, hn, smul_zero, add_zero]
  exact smul_ne_zero hc (smul_ne_zero hc ha)

theorem kill_solvable (w b x : V) :
    (-(x+w)+b) = (-x+b)+w+(-w-w) := by abel

def frame (x : V) : Mat :=
  if x 0 = 0 then !![x 0,1;x 1,0] else !![x 0,0;x 1,1]

theorem frame_det {x : V} (hx : x ≠ 0) : IsUnit (frame x).det := by
  apply isUnit_iff_ne_zero.mpr
  by_cases h : x 0 = 0
  · have hx1 : x 1 ≠ 0 := by
      intro h1
      apply hx
      funext i
      fin_cases i <;> simp [h,h1]
    simp [frame,h,det_fin_two,hx1]
  · simp [frame,h,det_fin_two]

theorem frame_action (x : V) : (frame x) *ᵥ ![1,0] = x := by
  funext i
  fin_cases i <;> by_cases h : x 0=0 <;>
    simp [frame,h,mulVec,dotProduct,Fin.sum_univ_two]

/-- Conjugating any nonzero translation by the full GL2 obtains all others. -/
theorem transitive {x y : V} (hx : x ≠ 0) (hy : y ≠ 0) :
    ∃ B : Mat, IsUnit B.det ∧ B *ᵥ x = y := by
  have h := frame_det hx
  refine ⟨frame y * (frame x)⁻¹,?_,?_⟩
  · rw [det_mul]
    have hinv : IsUnit (frame x)⁻¹.det := by
      apply isUnit_iff_ne_zero.mpr
      intro he
      have ha := (frame x).det_nonsing_inv_mul_det h
      rw [he, zero_mul] at ha
      exact zero_ne_one ha
    exact (frame_det hy).mul hinv
  · rw [← mulVec_mulVec]
    have hv : (frame x)⁻¹ *ᵥ x = ![1,0] := by
      calc
        _ = (frame x)⁻¹ *ᵥ (frame x *ᵥ ![1,0]) := by rw [frame_action]
        _ = _ := by rw [mulVec_mulVec,nonsing_inv_mul _ h,one_mulVec]
    rw [hv,frame_action]

variable {K : Type*} [Field K] [Algebra K ℂ]

/-- Evaluation on a punctured affine plane detects every polynomial.
The excluded point need not be algebraic. -/
theorem punctured (base value : V) (B : Mat) (hb : B.det ≠ 0)
    (orbit : ∀ p : MvPolynomial (Fin 2) K, aeval value p = 0 →
        ∀ w : V, w ≠ 0 → aeval (base + B *ᵥ w) p = 0) :
    AlgebraicIndependent K value := by
  apply algebraicIndependent_iff.mpr
  intro p hp
  apply MvPolynomial.map_injective (algebraMap K ℂ) (algebraMap K ℂ).injective
  rw [map_zero]
  apply MvPolynomial.funext_set (fun i => Set.univ \ {base i})
    (fun i => Set.infinite_univ.sdiff (Set.finite_singleton _))
  intro y hy
  rw [map_zero, MvPolynomial.eval_map]
  let w := B⁻¹ *ᵥ (y-base)
  have hv : base + B *ᵥ w = y := by
    unfold w
    rw [mulVec_mulVec, mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr hb), one_mulVec]
    abel
  have hw : w ≠ 0 := by
    intro hw
    rw [hw,mulVec_zero,add_zero] at hv
    exact (hy 0 (Set.mem_univ _)).2 (congrFun hv.symm 0)
  have hh := orbit p hp w hw
  rw [hv] at hh
  exact hh

theorem from_one_translation (value : V) (B : Mat) (hb : B.det ≠ 0)
    (N : V →ₗ[ℂ] V) (a b : V) (hn : ∀ x, N (N x) = 0) (ha : N a ≠ 0)
    (J : Set V) (hJ : a-N b ∈ J)
    (hconj : ∀ A : Mat, IsUnit A.det → ∀ x ∈ J, A *ᵥ x ∈ J)
    (orbit : ∀ p : MvPolynomial (Fin 2) K, aeval value p = 0 →
        ∀ w ∈ J, aeval (value + B *ᵥ w) p = 0) :
    AlgebraicIndependent K value := by
  apply punctured value value B hb
  intro p hp w hw
  obtain ⟨A,hA,he⟩ := transitive (nonzero N a b hn ha) hw
  exact orbit p hp w (he ▸ hconj A hA _ hJ)

end ATGNotes.SunsetOrbit
