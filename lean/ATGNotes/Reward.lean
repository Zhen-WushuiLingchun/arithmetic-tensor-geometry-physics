module

public import ATGNotes.ThreeSites
public import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Chapter 7. Put z = exp(-μ). The mode maximizes the exact finite score after
the common factor exp(n μ) has been removed. Boundary ties are included. -/
@[expose] public noncomputable section
namespace ATGNotes.Reward

def g (n : ℕ) (z : ℝ) (j : ℕ) : ℝ := n.choose j * z^j

theorem ratio {n k : ℕ} (hk : k ≤ n) (z : ℝ) :
    ((k:ℝ)+1) * g n z (k+1) = ((n:ℝ)-k) * z * g n z k := by
  have h : (n.choose (k+1):ℝ) * (k+1:ℝ) = n.choose k * ((n:ℝ)-k) := by
    simpa only [Nat.cast_mul, Nat.cast_add, Nat.cast_one, Nat.cast_sub hk]
      using congrArg (fun x : ℕ => (x:ℝ)) (Nat.choose_succ_right_eq n k)
  unfold g
  rw [pow_succ]
  linear_combination (z^k*z)*h

theorem march {f : ℕ → ℝ} {a b : ℕ} (h : a ≤ b)
    (step : ∀ k, a ≤ k → k < b → f k ≤ f (k+1)) : f a ≤ f b := by
  induction b, h using Nat.le_induction with
  | base => exact le_rfl
  | succ k hak ih =>
    exact (ih (by intro j h1 h2; exact step j h1 (by omega))).trans
      (step k hak (by omega))

theorem mode {z : ℝ} {n j : ℕ} (hz : 0 ≤ z) (hj : j ≤ n)
    (hlo : (j:ℝ)*(1+z) ≤ (n+1:ℝ)*z)
    (hhi : (n+1:ℝ)*z ≤ (j+1:ℝ)*(1+z)) (i : ℕ) (hi : i ≤ n) :
    g n z i ≤ g n z j := by
  rcases le_total i j with hij | hji
  · refine march (f:=g n z) hij ?_
    intro k _ hk
    have h : (k:ℝ)+1 ≤ j := by exact_mod_cast hk
    have h' : (k:ℝ)+1 ≤ (n-k:ℝ)*z := by nlinarith
    have h'' : 0 ≤ g n z k := by unfold g; positivity
    apply le_of_mul_le_mul_left _ (show (0:ℝ) < k+1 by positivity)
    rw [ratio (by omega)]
    exact mul_le_mul_of_nonneg_right h' h''
  · suffices -g n z j ≤ -g n z i from neg_le_neg_iff.mp this
    refine march (f:=fun a => -g n z a) hji ?_
    intro k hk h
    have h₁ : (j:ℝ) ≤ k := by exact_mod_cast hk
    have h₂ : (n-k:ℝ)*z ≤ (k:ℝ)+1 := by nlinarith
    have h₃ : 0 ≤ g n z k := by unfold g; positivity
    apply neg_le_neg
    apply le_of_mul_le_mul_left _ (show (0:ℝ) < k+1 by positivity)
    rw [ratio (by omega)]
    exact mul_le_mul_of_nonneg_right h₂ h₃

theorem optimal_sector {z : ℝ} {n j : ℕ} (hz : 0 ≤ z) (hj : 2*j ≤ n)
    (lo : (j:ℝ)*(1+z) ≤ (n+1:ℝ)*z)
    (hi : (n+1:ℝ)*z ≤ (j+1:ℝ)*(1+z)) (l k r : ℕ) (h : l+k+r=n) :
    j+(n-2*j)+j = n ∧ g n z l*g n z r ≤ g n z j*g n z j := by
  have h₁ := mode hz (show j ≤ n by omega) lo hi l (by omega)
  have h₂ := mode hz (show j ≤ n by omega) lo hi r (by omega)
  refine ⟨by omega, mul_le_mul h₁ h₂ ?_ ?_⟩ <;> unfold g <;> positivity

theorem penalty {z : ℝ} (hz : 0 ≤ z) (h₁ : z ≤ 1) (n l k r : ℕ) :
    (n.choose l:ℝ) * n.choose r * z^k ≤ (n.choose (n/2):ℝ)^2 := by
  have hl : (n.choose l:ℝ) ≤ n.choose (n/2) := by exact_mod_cast Nat.choose_le_middle l n
  have hr : (n.choose r:ℝ) ≤ n.choose (n/2) := by exact_mod_cast Nat.choose_le_middle r n
  rw [sq]
  exact (mul_le_of_le_one_right (by positivity) (pow_le_one₀ hz h₁)).trans
    (mul_le_mul hl hr (by positivity) (by positivity))

theorem six_at_two (l k r : ℕ) (h : l+k+r=6) :
    g 6 (1/2) l * g 6 (1/2) r ≤ g 6 (1/2) 2 * g 6 (1/2) 2 :=
  (optimal_sector (n:=6) (j:=2) (z:=1/2) (by norm_num) (by decide)
    (by norm_num) (by norm_num) l k r h).2

end ATGNotes.Reward
