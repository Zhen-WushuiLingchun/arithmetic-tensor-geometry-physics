module

public import ATGNotes.ThermalTrace
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Chapter 15. The cubic binomial recurrence, checked by a separate finite
telescoping proof. The passage to the Apéry limit uses estimates on the
regular solution (proved in the text by a positive parameter integral). -/
@[expose] public noncomputable section
namespace ATGNotes.Franel
open Real Filter Topology Finset

def f (n : ℕ) : ℝ := ∑ k ∈ range (n+1), (n.choose k : ℝ)^3

def recurrence (u : ℕ → ℝ) : Prop := ∀ n : ℕ,
    ((n:ℝ)+2)^2*u (n+2) =
      (7*(n+2:ℝ)*(n+1)+2)*u (n+1) + 8*(n+1:ℝ)^2*u n

def poly (m k : ℝ) : ℝ :=
  4*k^3 + (6-18*m)*k^2 + (27*m^2-15*m)*k + 10*m^2-14*m^3

def cert (m k : ℕ) : ℝ := poly m k * ((k:ℝ) * m.choose k)^3

theorem binom_down (n k : ℕ) :
    ((n:ℝ)+1) * n.choose k = (n+1-(k:ℝ)) * (n+1).choose k := by
  by_cases h : k ≤ n+1
  · have a := congrArg (Nat.cast : ℕ → ℝ) (Nat.choose_mul_succ_eq n k)
    rw [Nat.cast_mul, Nat.cast_mul, Nat.cast_sub h] at a
    push_cast at a
    exact (mul_comm _ _).trans (a.trans (mul_comm _ _))
  rw [Nat.choose_eq_zero_of_lt (show n < k by omega), Nat.choose_eq_zero_of_lt
    (show n+1 < k by omega)]
  simp

theorem binom_right (n k : ℕ) :
    ((k:ℝ)+1) * (n+1).choose (k+1) = (n+1-(k:ℝ))*(n+1).choose k := by
  rw [← binom_down]
  have a := congrArg (Nat.cast : ℕ → ℝ) (Nat.add_one_mul_choose_eq n k)
  push_cast at a
  exact (mul_comm _ _).trans a.symm

theorem telescope (n k : ℕ) :
    cert (n+2) (k+1) - cert (n+2) k =
    ((n:ℝ)+2)^3*(n+1)*(((n:ℝ)+2)^2*((n+2).choose k:ℝ)^3 -
       (7*((n:ℝ)+2)*(n+1)+2)*((n+1).choose k:ℝ)^3 -
       8*(n+1:ℝ)^2*(n.choose k:ℝ)^3) := by
  have h := binom_down (n+1) k
  have g := binom_right (n+1) k
  rw [Nat.cast_add, Nat.cast_one, add_assoc, one_add_one_eq_two] at h g
  unfold cert
  rw [Nat.cast_add k, Nat.cast_one, g]
  have e : (((n:ℝ)+2)*((n+1)*n.choose k)) =
      (n+1-(k:ℝ)) * (n+2-(k:ℝ)) * (n+2).choose k := by
    rw [binom_down]
    linear_combination (n+1-(k:ℝ)) * h
  unfold poly
  push_cast
  linear_combination
    ((n:ℝ)+1)*(7*(n+2)*(n+1)+2) * congrArg (fun x : ℝ => x^3) h +
    8 * congrArg (fun x : ℝ => x^3) e

theorem recurrence_f : recurrence f := by
  intro n
  have a := Finset.sum_congr (s₁:=range (n+3)) rfl (fun k _ => telescope n k)
  rw [Finset.sum_range_sub, ← Finset.mul_sum, Finset.sum_sub_distrib,
     Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum] at a
  have z : cert (n+2) (n+3) = 0 := by
    simp [cert]
  have y : cert (n+2) 0 = 0 := by simp [cert]
  rw [z,y,sub_zero] at a
  have b : (∑ k ∈ range (n+3), ((n+1).choose k : ℝ)^3) = f (n+1) := by
    rw [sum_range_succ]
    simp [f]
  have c : (∑ k ∈ range (n+3), (n.choose k : ℝ)^3) = f n := by
    rw [sum_range_succ, sum_range_succ]
    simp [f,Nat.choose_eq_zero_of_lt (show n < n+2 by omega)]
  rw [b,c] at a
  have key := (mul_eq_zero.mp a.symm).resolve_left (by positivity)
  change ((n:ℝ)+2)^2*f (n+2) - _ - _ = 0 at key
  linarith

def g : ℕ → ℝ
  | 0 => 0
  | 1 => 1
  | n+2 => ((7*((n:ℝ)+2)*(n+1)+2)*g (n+1) + 8*(n+1:ℝ)^2*g n)/((n:ℝ)+2)^2

theorem recurrence_g : recurrence g := by
  intro n
  rw [g,mul_div_cancel₀ _ (by positivity)]

theorem uniqueness {a b : ℕ → ℝ} (ha : recurrence a) (hb : recurrence b)
    (h0 : a 0 = b 0) (h1 : a 1 = b 1) : a = b := by
  funext n
  induction n using Nat.twoStepInduction with
  | zero => exact h0
  | one => exact h1
  | more n ih jh =>
    apply mul_left_cancel₀ (show ((n:ℝ)+2)^2 ≠ 0 by positivity)
    rw [ha n,hb n,ih,jh]

/-- The two initial coefficients, the differential equation away from
the constant term and the bounds on the real integral are external inputs. -/
structure Regular (a : ℕ → ℝ) : Prop where
  start : a 0 = π^2/4
  slope : 8*a 1 = 6-2*a 0
  next : ∀ n : ℕ, 8*((n:ℝ)+2)^2*a (n+2) =
    ((n:ℝ)+1)^2*a n - (7*((n:ℝ)+2)*(n+1)+2)*a (n+1)
  bounded : ∀ n : ℕ, 0 < a n ∧ 8^n*a n ≤ a 0

theorem regular_relation {a : ℕ → ℝ} (ha : Regular a) (n : ℕ) :
    (-8:ℝ)^n*a n = f n * (π^2/4) - 6*g n := by
  have eq : (fun n => (-8:ℝ)^n*a n) = (fun n => f n * (π^2/4) - 6*g n) := by
    apply uniqueness
    · intro n
      simp only [pow_succ]
      linear_combination 8*(-8:ℝ)^n * ha.next n
    · intro n
      dsimp
      linear_combination (π^2/4)*recurrence_f n - 6*recurrence_g n
    · simp [f,g,ha.start]
    · norm_num [f,g,Finset.sum_range_succ]
      linarith [ha.start,ha.slope]
  exact congrFun eq n

theorem grow (n : ℕ) : (n:ℝ)+1 ≤ f (n+1) := by
  have a := single_le_sum (f:= fun k => ((n+1).choose k:ℝ)^3)
      (s:=range (n+1+1)) (fun k _ => by positivity)
      (show (1:ℕ) ∈ range (n+1+1) by simp)
  rw [Nat.choose_one_right, Nat.cast_add, Nat.cast_one] at a
  exact (le_self_pow₀ (show 1 ≤ (n:ℝ)+1 by simp) (by decide : 3 ≠ 0)).trans a

theorem f_pos (n : ℕ) : 0 < f n := by
  cases n with
  | zero => simp [f]
  | succ n => exact lt_of_lt_of_le (by positivity) (grow n)

theorem apery_error {a : ℕ → ℝ} (ha : Regular a) (n : ℕ) :
    0 < (-1:ℝ)^n*(π^2/24-g n/f n) ∧
    (-1:ℝ)^n*(π^2/24-g n/f n) ≤ π^2/24/f n := by
  have pos := f_pos n
  have key : (-1:ℝ)^n*(π^2/24-g n/f n) = 8^n*a n/(6*f n) := by
    have h := regular_relation ha n
    have u : (-1:ℝ)^n*(-8:ℝ)^n = 8^n := by rw [← mul_pow]; norm_num
    field_simp
    linear_combination -24*(-1:ℝ)^n*h + 24*a n*u
  rw [key]
  have hab := ha.bounded n
  constructor
  · have := hab.1
    positivity
  · field_simp
    linarith [hab.2,ha.start]

theorem apery_limit {a : ℕ → ℝ} (ha : Regular a) :
    Tendsto (fun n => g n/f n) atTop (𝓝 (π^2/24)) := by
  have fg : Tendsto f atTop atTop := by
    refine tendsto_atTop_mono' atTop ?_ tendsto_natCast_atTop_atTop
    filter_upwards [eventually_ge_atTop 1] with n hn
    cases n with
    | zero => omega
    | succ n => simpa using grow n
  have h := tendsto_const_nhds.div_atTop fg (a:=(π^2/24:ℝ))
  rw [Metric.tendsto_nhds]
  intro ε hε
  filter_upwards [h.eventually (gt_mem_nhds hε)] with n hn
  simp only [Real.dist_eq,abs_sub_comm (g n / f n)]
  have he := apery_error ha n
  have e := abs_of_pos he.1
  rw [abs_mul,abs_pow,abs_neg,abs_one,one_pow,one_mul] at e
  rw [e]
  exact he.2.trans_lt hn

end ATGNotes.Franel
