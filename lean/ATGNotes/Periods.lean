module

public import ATGNotes.ThreeTables
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination

/-! Finite arithmetic and algebra in the period chapter.
The orbit and approximation inputs are not formalized in this file. -/
@[expose] public section
namespace ATGNotes.Periods

/-- An odd quotient is a witness to the exact 2-adic order, for every a. -/
theorem kummer_order (a : ℕ) :
    ∃ t : ℤ, 5^(2^a) = 1 + 2^(a+2)*(2*t+1) := by
  induction a with
  | zero => exact ⟨0, by norm_num⟩
  | succ a ih =>
    obtain ⟨t,ht⟩ := ih
    refine ⟨t + 2^a * (2*t+1)^2, ?_⟩
    rw [pow_succ (2:ℕ), pow_mul, ht]
    ring

theorem gaussian_thirteen (a b : ℤ) :
    13 ∣ a+5*b ↔ ∃ c d : ℤ, a=3*c-2*d ∧ b=2*c+3*d := by
  constructor
  · rintro ⟨q,hq⟩
    refine ⟨3*q-b, b-2*q, ?_, ?_⟩ <;> omega
  · rintro ⟨c,d,rfl,rfl⟩
    exact ⟨c+d,by ring⟩

theorem dual_action {R : Type} [Field R] (k c x y : R) (hc : c ≠ 0) :
    (x + k*y) - k/c*(c*y) = x ∧ (1/c)*(c*y)=y := by
  constructor <;> field_simp
  ring

theorem legendre_cancel {R : Type} [CommRing R] (m K E C H : R) :
    (E-(1-m)*K)*(H-C) + (1-m)*(E-K)*C +
      (E-K)*(m*C-H) + m*K*(C-H) = 0 := by ring

theorem legendre_det (K E C H p : ℂ) (h : K*H+E*C-K*C=p/2) :
    (4*K)*(4*Complex.I*(C-H))-(4*E)*(4*Complex.I*C) = -8*p*Complex.I := by
  linear_combination -16*Complex.I*h

theorem recover (K E C H p : ℝ) (hp : p ≠ 0) (h : K*H+E*C-K*C=p/2) :
    K/p*(H/p)+E/p*(C/p)-K/p*(C/p)=1/(2*p) := by
  field_simp
  linarith

theorem picard_fuchs (m K K' K'' E E' : ℝ)
    (h₁ : E = 2*m*(1-m)*K' + (1-m)*K)
    (h₂ : E' = 2*m*(1-m)*K''+(3-5*m)*K'-K)
    (h₃ : 2*m*E' = E-K) (hm : m ≠ 0) :
    m*(1-m)*K''+(1-2*m)*K'-K/4 = 0 := by
  apply mul_left_cancel₀ (show 4*m ≠ 0 from mul_ne_zero (by norm_num) hm)
  linear_combination h₁ - 2*m*h₂ + h₃

theorem legendre_shift (m x : ℝ) :
    (x+(1+m)/3)*(x+(1+m)/3-1)*(x+(1+m)/3-m) =
      x^3-(1-m+m^2)/3*x + (1+m)*(2*m-1)*(2-m)/27 := by ring

theorem discriminant (m : ℝ) :
    -4*(-(1-m+m^2)/3)^3 - 27*((1+m)*(2*m-1)*(2-m)/27)^2 =
      m^2*(1-m)^2 := by ring

def j (m : ℚ) := 256*(1-m+m^2)^3 / (m^2*(1-m)^2)

theorem pendulum : j (1/3) = 21952/9 ∧ ¬(9:ℤ) ∣ 21952 := by
  exact ⟨by norm_num [j], by decide⟩

theorem sunrise : j (125/189) = 21302308926361/8930250000 ∧
    ¬(8930250000:ℤ) ∣ 21302308926361 := by
  exact ⟨by norm_num [j], by decide⟩

def shuffle : List ℕ → List ℕ → List (List ℕ)
  | [], t => [t]
  | s, [] => [s]
  | x::s, y::t =>
    (shuffle s (y::t)).map (x::·) ++ (shuffle (x::s) t).map (y::·)
termination_by s t => s.length + t.length

theorem shuffle_four :
    let L := shuffle [1,0] [1,0]
    L.length=6 ∧ L.count [1,0,1,0] = 2 ∧ L.count [1,1,0,0] = 4 := by
  simp only [shuffle]
  decide

theorem shuffle_five :
    let L := shuffle [1,0] [1,0,0]
    L.length=10 ∧ L.count [1,0,1,0,0]=3 ∧ L.count [1,0,0,1,0]=1 ∧
    L.count [1,1,0,0,0]=6 := by
  simp only [shuffle]
  decide

def words : ℕ → ℕ
  | 0 => 1
  | 1 => 0
  | 2 => 1
  | n+3 => words n + words (n+1)

theorem dimension_prefix :
    (List.range 13).map words = [1,0,1,1,1,2,2,3,4,5,7,9,12] := by decide

/-- Returns zero if no hit occurs in the block, else the index of the first
hit. The initial inputs are step 1, (a,b,c)=(3,4,5). -/
def first (k : ℕ) : ℕ → ℕ → ℤ → ℤ → ℤ → ℕ
  | 0, _, _, _, _ => 0
  | n+1, q, a, b, c =>
    if 10^k * (c-a) ≤ 2*c then q else first k n (q+1) (3*a-4*b) (4*a+3*b) (5*c)

theorem probability_test (a c : ℝ) (hc : 0 < c) (k : ℕ) :
    (c-a)/(2*c) ≤ 1/10^k ↔ 10^k*(c-a) ≤ 2*c := by
  rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul, mul_comm]

set_option maxRecDepth 4096 in
set_option maxHeartbeats 1400000 in
theorem steps :
    first 1 7 1 3 4 5 = 7 ∧ first 2 27 1 3 4 5 = 27 ∧
    first 3 61 1 3 4 5 = 61 ∧ first 4 61 1 3 4 5 = 61 := by decide +kernel

end ATGNotes.Periods
