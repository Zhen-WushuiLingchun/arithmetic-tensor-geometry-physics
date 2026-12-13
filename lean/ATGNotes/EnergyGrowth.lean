module

public import Mathlib.Analysis.SpecialFunctions.Log.Base
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Explicit finite energy bound. D is the one-copy cumulative dimension and
W is the twelve-copy one. No Hilbert space or VOAs are axiomatized. The inputs
are finite-dimensional inequalities extracted from the top-pole identity. -/
@[expose] public noncomputable section
namespace ATGNotes.EnergyGrowth
open Real Finset

def seeds := ∑ j ∈ range 13, Nat.choose 12 j * Nat.choose (64-j) j

theorem count_seed : seeds = 5053491824239 := by
  unfold seeds
  simp only [Nat.choose_eq_descFactorial_div_factorial]
  decide +kernel

def scale (k : ℕ) := 64 * 4^k

theorem bracket {H : ℕ} (h : 64 ≤ H) : ∃ k, scale k ≤ H ∧ H < scale (k+1) := by
  have he : ∃ n, H < scale n := by
    refine ⟨H, ?_⟩
    unfold scale
    have : H < 4^H := Nat.lt_pow_self (by decide)
    omega
  obtain hs := Nat.find_spec he
  cases e : Nat.find he with
  | zero =>
      rw [e] at hs
      simp [scale] at hs
      omega
  | succ k =>
      refine ⟨k, le_of_not_gt (Nat.find_min he (m:=k) (by omega)), ?_⟩
      rwa [e] at hs

theorem log_step {x y : ℝ} (k : ℕ) (hx : 0 < x) (hy : 0 < y)
    (h : x^2 ≤ (2*(scale k:ℝ))^2*y) :
    2*logb 2 x - 14 - 4*k ≤ logb 2 y := by
  have hs : 2*(scale k : ℝ) = 2^(7+2*k) := by
    unfold scale
    push_cast
    rw [pow_add,pow_mul]
    norm_num
    ring
  rw [hs] at h
  have hl := logb_le_logb_of_le (by norm_num : (1:ℝ)<2) (by positivity) h
  rw [logb_pow, logb_mul (by positivity) hy.ne', logb_pow, logb_pow,
    logb_self_eq_one (by norm_num : (1:ℝ)<2)] at hl
  push_cast at hl
  linarith

theorem recurrence {W : ℕ → ℝ} (hW : ∀ n, 0 < W n)
    (hs : (seeds:ℝ) ≤ W 64)
    (hd : ∀ n, 64 ≤ n → ∃ d : ℝ, W n ≤ 2*(n:ℝ)*d ∧ d^2 ≤ W (4*n)) (k : ℕ) :
    24*(2:ℝ)^k+18+4*k ≤ logb 2 (W (scale k)) := by
  induction k with
  | zero =>
      have h : (2:ℝ)^42 ≤ W 64 := le_trans (by rw [count_seed]; norm_num) hs
      have h₀ := logb_le_logb_of_le (by norm_num : (1:ℝ)<2) (by positivity) h
      rw [logb_pow, logb_self_eq_one (by norm_num : (1:ℝ)<2)] at h₀
      norm_num [scale] at h₀ ⊢
      exact h₀
  | succ k ih =>
      have hk : 64 ≤ scale k := by
        unfold scale
        have h : 0 < 4^k := by positivity
        omega
      obtain ⟨d,hd₁,hd₂⟩ := hd (scale k) hk
      have he : scale (k+1) = 4*scale k := by unfold scale; ring
      have hh : W (scale k)^2 ≤ (2*(scale k:ℝ))^2 * W (scale (k+1)) := by
        rw [he]
        refine (pow_le_pow_left₀ (hW _).le hd₁ 2).trans ?_
        rw [mul_pow]
        gcongr
      have ht := log_step k (hW _) (hW _) hh
      rw [pow_succ]
      push_cast
      linarith

theorem growth {D W : ℕ → ℝ} (hD : Monotone D) (hp : ∀ n, 0 < D n)
    (h2 : 2 ≤ D 2) (hW : ∀ n, 0 < W n) (hc : ∀ n, W n ≤ D n ^ 12)
    (hs : (seeds:ℝ) ≤ W 64)
    (hd : ∀ n, 64 ≤ n → ∃ d : ℝ, W n ≤ 2*(n:ℝ)*d ∧ d^2 ≤ W (4*n))
    {H : ℕ} (h : 2 ≤ H) : √(H:ℝ)/8 ≤ logb 2 (D H) := by
  by_cases hl : 64 ≤ H
  · obtain ⟨k, hk, hu⟩ := bracket hl
    have hlog := logb_le_logb_of_le (by norm_num : (1:ℝ)<2) (hW (scale k)) (hc _)
    rw [logb_pow] at hlog
    have hsqrt : √(H:ℝ) ≤ 16*(2:ℝ)^k := by
      refine Real.sqrt_le_iff.mpr ⟨by positivity,?_⟩
      have he : (scale (k+1):ℝ) = (16*(2:ℝ)^k)^2 := by
        unfold scale
        push_cast
        rw [pow_succ,mul_pow,← pow_mul, Nat.mul_comm k 2,pow_mul]
        norm_num
        ring
      rw [← he]
      exact_mod_cast hu.le
    have lo := recurrence hW hs hd k
    have hi := logb_le_logb_of_le (by norm_num : (1:ℝ)<2) (hp _) (hD hk)
    norm_num at hlog
    linarith [Nat.cast_nonneg (α:=ℝ) k]
  · have hh := logb_le_logb_of_le (by norm_num : (1:ℝ)<2)
        (by norm_num : (0:ℝ)<2) (h2.trans (hD h))
    rw [logb_self_eq_one (by norm_num : (1:ℝ)<2)] at hh
    have hu : √(H:ℝ) ≤ 8 := by
      refine Real.sqrt_le_iff.mpr ⟨by norm_num, ?_⟩
      norm_num
      exact_mod_cast le_of_not_ge hl
    linarith

end ATGNotes.EnergyGrowth
