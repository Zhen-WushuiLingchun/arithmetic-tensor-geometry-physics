module

public import ATGNotes.ZetaInterface
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Four spin-1/2 conformal blocks. The KZ equation and Gauss connection
formula enter in the text. We check the algebra after the scalar prefactor
is removed, a change of basis and the odd Taylor coefficients. -/
@[expose] public noncomputable section
namespace ATGNotes.SpinBlocks
open Matrix
abbrev M := Matrix (Fin 2) (Fin 2) ℝ
def A : M := !![-3/2,0;0,1/2]
def B (r : ℝ) : M := !![0,-r;-r,1]
def P (r : ℝ) : M := !![-1/2,r;r,1/2]
def comm (u v : M) := u*v-v*u

theorem recouple {r : ℝ} (h : r^2=3/4) :
    P r*P r=1 ∧ P r*A*P r = -(B r) := by
  constructor <;> ext i j <;> fin_cases i <;> fin_cases j <;>
    norm_num [A, B, P, Matrix.mul_apply, Fin.sum_univ_two] <;> nlinarith

theorem second (r : ℝ) :
    comm A (B r) = !![0,2*r;-2*r,0] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [comm, A, B, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem third {r : ℝ} (h : r^2=3/4) :
    comm (A-B r) (comm A (B r)) = !![-3,-2*r;-2*r,3] := by
  rw [second]
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [comm, A, B, Matrix.mul_apply, Fin.sum_univ_two] <;> nlinarith

theorem first_column {r : ℝ} (h : r^2=3/4) :
    (P r*comm A (B r)) 0 0 = -3/2 ∧
    (P r*comm A (B r)) 1 0 = -r ∧
    (P r*comm (A-B r) (comm A (B r))) 0 0 = 0 ∧
    (P r*comm (A-B r) (comm A (B r))) 1 0 = -4*r := by
  rw [third h,second]
  norm_num [P, Matrix.mul_apply, Fin.sum_univ_two]
  repeat' apply And.intro
  all_goals nlinarith

theorem eliminate (x h r u v du dv ddu : ℝ) (hx : x ≠ 1) (hr : r^2=3/4)
    (hu : (1-x)*du + h*(3*u/2+r*v) = 0)
    (hv : x*(1-x)*dv-2*h*(1-x)*v + h*x*(r*u+v/2) = 0)
    (hu' : (1-x)*ddu-du + h*(3*du/2+r*dv) = 0) :
    x*(1-x)*ddu+((4*h-1)*x-2*h)*du - 3*h^2*u = 0 := by
  apply mul_left_cancel₀ (sub_ne_zero.mpr (Ne.symm hx))
  linear_combination x*(1-x)*hu' - r*h*hv - h*(2-5*x/2)*hu + h^2*x*u*hr

def Cmat (c p q : ℝ) : M := !![-c,p;q,c]
def change (d : ℝ) : M := !![1,0;0,d]

theorem involution (c p q : ℝ) (h : c^2 + p*q = 1) :
    Cmat c p q * Cmat c p q = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Cmat, Matrix.mul_apply, Fin.sum_univ_two] <;> nlinarith

theorem normalize (c p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    let t := Real.sqrt (p*q)
    let d := t/p
    0 < d ∧ Cmat c p q * change d = change d * Cmat c t t ∧
    Cmat c t t = (Cmat c t t)ᵀ := by
  dsimp
  refine ⟨by positivity, ?_, ?_⟩
  · have ht := Real.sq_sqrt (mul_pos hp hq).le
    ext i j
    fin_cases i <;> fin_cases j <;>
      norm_num [Cmat, change, Matrix.mul_apply, Fin.sum_univ_two] <;>
      field_simp
    nlinarith [Real.sq_sqrt (mul_pos hq hp).le]
  · ext i j
    fin_cases i <;> fin_cases j <;> rfl

open MvPolynomial ZetaInterface

theorem rescale {K L I : Type*} [Field K] [Field L] [Algebra K L]
    {x : I → L} (hx : AlgebraicIndependent K x) (a : I → K) (h : ∀ i, a i ≠ 0) :
    AlgebraicIndependent K (fun i => algebraMap K L (a i) * x i) := by
  let f : MvPolynomial I K →ₐ[K] MvPolynomial I K := aeval fun i => C (a i)*X i
  let g : MvPolynomial I K →ₐ[K] MvPolynomial I K := aeval fun i => C (a i)⁻¹*X i
  have he : g.comp f = AlgHom.id K _ := by
    ext i : 1
    simp only [AlgHom.comp_apply,AlgHom.id_apply, f,g,aeval_X,map_mul,aeval_C,
      MvPolynomial.algebraMap_eq]
    rw [← mul_assoc, ← map_mul, mul_inv_cancel₀ (h i), map_one, one_mul]
  have hf : Function.Injective f := by
    apply Function.LeftInverse.injective (g:=g)
    exact fun p => DFunLike.congr_fun he p
  have e : (aeval x).comp f = aeval (R:=K) (fun i => algebraMap K L (a i) * x i) := by
    ext i
    simp [f]
  rw [algebraicIndependent_iff_injective_aeval, ← e]
  exact (algebraicIndependent_iff_injective_aeval.mp hx).comp hf

theorem coeff_neq (n : ℕ) (hn : 2 ≤ n) : 2^(n+1) < 3^n := by
  induction n,hn using Nat.le_induction with
  | base => decide
  | succ k hk ih => rw [pow_succ _ (k+1),pow_succ 3]; omega

def factor (n : ℕ) : Base := (2^(n+1) - 1 - 3^n) / (n:Base)

theorem odd_factors (H : OddInput) :
    AlgebraicIndependent Base (fun i =>
      algebraMap Base ℂ (factor (2*i+3)) * odd i) := by
  refine rescale (over_pi H) (fun i => factor (2*i+3)) fun i => ?_
  unfold factor
  have hn : 2 ≤ 2*i+3 := by omega
  apply div_ne_zero _ (Nat.cast_ne_zero.mpr (by omega))
  intro he
  have h : (2:Base)^(2*i+3+1) = 3^(2*i+3)+1 := sub_eq_iff_eq_add.mp (sub_eq_zero.mp he)
  have hu : (2:ℕ)^(2*i+3+1) = 3^(2*i+3)+1 := by exact_mod_cast h
  have := coeff_neq _ hn
  omega

end ATGNotes.SpinBlocks
