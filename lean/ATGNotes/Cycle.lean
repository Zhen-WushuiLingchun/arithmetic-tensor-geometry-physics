module

public import ATGNotes.ThreeTables
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases

/-! One large wrap-around term and n small terms.
The product around the directed cycle, not the separate sizes, fixes the nullity. -/
@[expose] public noncomputable section
namespace ATGNotes.Cycle
open Matrix Module

variable (n : ℕ) (u t : ℂ)

def mat : Matrix (Fin (n+1)) (Fin (n+1)) ℂ :=
  Matrix.of fun i => Fin.cases
    (fun j => (if j = 0 then 1 else 0) - if j = Fin.last n then u^n else 0)
    (fun k j => (if j = k.succ then 1 else 0) - if j = k.castSucc then t else 0) i

def big : Matrix (Fin (n+1)) (Fin (n+1)) ℂ :=
  Matrix.of fun i j => if i = 0 ∧ j = Fin.last n then u^n else 0

def small : Matrix (Fin (n+1)) (Fin (n+1)) ℂ :=
  Matrix.of fun i => Fin.cases (fun _ => 0) (fun k j => if j = k.castSucc then t else 0) i

theorem split : mat n u t + big n u + small n t = 1 := by
  ext i j
  induction i using Fin.cases with
  | zero => simp [mat, big, small, Matrix.one_apply, eq_comm]
  | succ k => simp [mat, big, small, Matrix.one_apply, eq_comm]

theorem agrees_three : mat 2 u t = ThreeTables.core u t := by
  ext i j
  induction i using Fin.cases with
  | zero => fin_cases j <;> norm_num [mat, ThreeTables.core, Fin.last]
  | succ k =>
    simp only [mat, Matrix.of_apply, Fin.cases_succ]
    fin_cases k <;> fin_cases j <;> norm_num [ThreeTables.core]

theorem apply_zero (x : Fin (n+1) → ℂ) :
    (mat n u t *ᵥ x) 0 = x 0 - u^n*x (Fin.last n) := by
  simp [mat, Matrix.mulVec, dotProduct, sub_mul, Finset.sum_sub_distrib, ite_mul]

theorem apply_succ (x : Fin (n+1) → ℂ) (k : Fin n) :
    (mat n u t *ᵥ x) k.succ = x k.succ - t*x k.castSucc := by
  simp [mat, Matrix.mulVec, dotProduct, sub_mul, Finset.sum_sub_distrib, ite_mul]

def ray : Fin (n+1) → ℂ := fun i => t^i.val

theorem ray_ne_zero : ray n t ≠ 0 := by
  intro e
  have h := congrFun e 0
  simp [ray] at h

theorem eigen (h : u*t=1) : mat n u t *ᵥ ray n t = 0 := by
  funext i
  induction i using Fin.cases with
  | zero =>
    rw [apply_zero]
    simp [ray, ← mul_pow, h]
  | succ j =>
    rw [apply_succ]
    simp [ray, pow_succ, mul_comm]

theorem kernel (h : u*t=1) :
    (mat n u t).mulVecLin.ker = Submodule.span ℂ {ray n t} := by
  ext x
  rw [LinearMap.mem_ker, Submodule.mem_span_singleton]
  constructor
  · intro e
    rw [Matrix.mulVecLin_apply] at e
    refine ⟨x 0, ?_⟩
    funext i
    induction i using Fin.induction with
    | zero => simp [ray]
    | succ j ih =>
      have a := congrFun e j.succ
      rw [apply_succ, Pi.zero_apply, sub_eq_zero] at a
      simp only [Pi.smul_apply, smul_eq_mul, ray, Fin.val_succ,
        Fin.val_castSucc, pow_succ] at ih ⊢
      rw [a, ← ih]
      ring
  · rintro ⟨c,rfl⟩
    rw [map_smul, Matrix.mulVecLin_apply, eigen n u t h, smul_zero]

theorem rank_cycle (h : u*t=1) : (mat n u t).rank = n := by
  have e := (mat n u t).mulVecLin.finrank_range_add_finrank_ker
  rw [kernel n u t h, finrank_span_singleton (ray_ne_zero n t), finrank_pi,
    Fintype.card_fin] at e
  exact Nat.add_right_cancel e

end ATGNotes.Cycle
