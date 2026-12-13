module

public import ATGNotes.Jacobian
public import Mathlib.Data.Nat.Choose.Basic
public import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Fixed-weight coefficients of the closed-string expansion. X i in the
polynomial ring stands for Z_(2 i + 3). The kinematics use two separate
formal indices a and b. This file starts at the log formula, eq. (12) of
Zagier--Zerbini with the common sign convention, and forms its exponential
by the finite convolution relevant to each coefficient. -/
@[expose] public noncomputable section
namespace ATGNotes.Angular
open MvPolynomial Finset

variable {K : Type*} [Field K]

def logTerm (K : Type*) [Field K] (a j : ℕ) : MvPolynomial ℕ K :=
  if j%2=0 then
    C ((2:K)*Nat.choose (a+j) a / (j+1)) * X (a+3*(j/2))
  else 0

def power (K : Type*) [Field K] : ℕ → ℕ → ℕ → MvPolynomial ℕ K
  | 0, a, b => if a=0 ∧ b=0 then 1 else 0
  | r+1, a, b => ∑ i ∈ range (a+1), ∑ j ∈ range b,
      logTerm K i j * power K r (a-i) (b-(j+1))

def ep (K : Type*) [Field K] (a b : ℕ) : MvPolynomial ℕ K :=
  ∑ r ∈ range (b+1), C ((r.factorial : K)⁻¹) * power K r a b

def atBase (K : Type*) [Field K] : MvPolynomial ℕ K →ₐ[K] K :=
  aeval (fun i => if i=0 then (1:K) else 0)

def jet (p : ℕ) (f : MvPolynomial ℕ K) := atBase K (pderiv p f)

theorem origin (a j : ℕ) :
    atBase K (logTerm K a j) = if a=0 ∧ j=0 then 2 else 0 := by
  by_cases h : a=0 ∧ j=0
  · rcases h with ⟨rfl,rfl⟩
    simp [atBase,logTerm]
  by_cases hj : j%2=0
  · have hn : a+3*(j/2) ≠ 0 := by omega
    simp only [atBase,logTerm,h,hj, ↓reduceIte, map_mul, aeval_X,hn,mul_zero]
  simp [logTerm,h,hj]

theorem atom_jet {a p : ℕ} (ha : p ≤ a) (j : ℕ) :
    jet (K:=K) p (logTerm K a j) = if a=p ∧ j=0 then 2 else 0 := by
  classical
  by_cases h : a=p ∧ j=0
  · rcases h with ⟨rfl,rfl⟩
    simp [logTerm,jet]
  by_cases hj : j%2=0
  · have hn : a+3*(j/2) ≠ p := by omega
    simp [logTerm,hj,h,jet,hn]
  simp [logTerm,hj,h,jet]

theorem base_power (r a b : ℕ) :
    atBase K (power K r a b) = if a=0 ∧ b=r then 2^r else 0 := by
  induction r generalizing a b with
  | zero => simp [power, apply_ite (atBase K)]
  | succ r ih =>
    cases b with
    | zero => simp [power]
    | succ b =>
      simp only [power, map_sum, map_mul, origin, ih]
      rw [sum_eq_single_of_mem 0 (mem_range.mpr (by omega))]
      · rw [sum_eq_single_of_mem 0 (mem_range.mpr (by omega))]
        · simp [pow_succ', mul_ite]
        · intro j _ hj; simp [hj]
      · intro i _ hi; simp [hi]

theorem step_jet (p r a b : ℕ) :
    jet (K:=K) p (power K (r+1) a b) =
    (∑ i ∈ range (a+1), ∑ j ∈ range b,
      jet p (logTerm K i j) * atBase K (power K r (a-i) (b-(j+1)))) +
    ∑ i ∈ range (a+1), ∑ j ∈ range b,
      atBase K (logTerm K i j) * jet p (power K r (a-i) (b-(j+1))) := by
  simp only [jet, power, map_sum, pderiv_mul, map_add, map_mul, sum_add_distrib]

theorem power_jet (r b : ℕ) {a p : ℕ} (ha : p ≤ a) :
    jet (K:=K) p (power K r a b) =
    if a=p ∧ b=r then r*(2:K)^r else 0 := by
  induction r generalizing a b with
  | zero => simp [power,jet,apply_ite (pderiv p)]
  | succ r ih =>
    rw [step_jet]
    cases b with
    | zero => simp
    | succ b =>
      simp only [base_power, origin]
      rw [sum_eq_single_of_mem a (mem_range.mpr (by omega))]
      · rw [sum_eq_single_of_mem 0 (mem_range.mpr (by omega))]
        · rw [sum_eq_single_of_mem 0 (mem_range.mpr (by omega))]
          · rw [sum_eq_single_of_mem 0 (mem_range.mpr (by omega))]
            · simp only [atom_jet ha, Nat.sub_zero, Nat.sub_self, Nat.succ_sub_succ_eq_sub,
                Nat.zero_add, ih (a:=a) (b:=b) ha]
              by_cases h : a=p ∧ b=r
              · simp [h.1,h.2]; ring
              · by_cases e : a=p
                · have f : b ≠ r := fun t => h ⟨e,t⟩
                  simp [f]
                · simp [e]
            · intro j _ hj; simp [hj]
          · intro i _ hi; simp [hi]
        · intro j _ hj; simp [atom_jet ha,hj]
      · intro i hi h
        have hn : a-i ≠ 0 := by have := mem_range.mp hi; omega
        simp [hn]

theorem diagonal_rule (b : ℕ) {a p : ℕ} (ha : p ≤ a) :
    jet (K:=K) p (ep K a b) =
      if a=p then (b.factorial:K)⁻¹ * (b * (2:K)^b) else 0 := by
  have rule (r : ℕ) : jet p (C ((r.factorial : K)⁻¹) * power K r a b) =
      (r.factorial:K)⁻¹ * jet p (power K r a b) := by
    simp [jet,atBase]
  have step : jet p (ep K a b) = ∑ r ∈ range (b+1),
        jet p (C ((r.factorial : K)⁻¹) * power K r a b) := by
    simp only [ep, jet, map_sum]
  rw [step, sum_eq_single_of_mem b (mem_range.mpr (by omega))]
  · simp [rule, power_jet _ _ ha, mul_ite]
  · intro r _ hr; simp [rule, power_jet _ _ ha, Ne.symm hr]


theorem fixed_weight [CharZero K] {L I : Type*} [Field L] [Algebra K L]
    [Fintype I] [LinearOrder I] {z : ℕ → L} (hz : AlgebraicIndependent K z)
    {w : ℕ} {a b : I → ℕ} (hw : ∀ i, 2*a i + 3*b i = w)
    (hb : ∀ i, 0 < b i) (hs : StrictMono b) :
    AlgebraicIndependent K (fun i => aeval z (ep K (a i) (b i))) := by
  let m := (atBase K).mapMatrix (Jacobian.minor (fun i => ep K (a i) (b i)) a)
  have he (i j : I) : m i j = jet (a j) (ep K (a i) (b i)) := rfl
  have ht : m.IsLowerTriangular := by
    intro i j hij
    have hd := hs (show i < j from hij)
    have hu : a j < a i := by have := hw i; have := hw j; omega
    rw [he, diagonal_rule _ hu.le]
    simp [hu.ne']
  have hn : m.det ≠ 0 := by
    rw [Matrix.det_of_isLowerTriangular m ht]
    refine Finset.prod_ne_zero_iff.mpr fun i _ => ?_
    rw [he, diagonal_rule _ le_rfl]
    simp only [↓reduceIte]
    have hp : (b i:K) ≠ 0 := Nat.cast_ne_zero.mpr (hb i).ne'
    have hq : ((b i).factorial : K) ≠ 0 :=
      Nat.cast_ne_zero.mpr (Nat.factorial_pos _).ne'
    exact mul_ne_zero (inv_ne_zero hq) (mul_ne_zero hp (pow_ne_zero _ two_ne_zero))
  exact Jacobian.evaluate (P:=fun i => ep K (a i) (b i)) (col:=a) hz
    (fun i => if i=0 then 1 else 0) hn

end ATGNotes.Angular
