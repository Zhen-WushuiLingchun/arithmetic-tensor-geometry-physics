module

public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import ATGNotes.Walk
public import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases

/-! Two-eigenvalue modular flows. The chord constraints on all matrix units
are equivalent to a single window. The step from the window to an asymptotic
first-return time invokes the external subspace theorem in the lecture. -/
@[expose] public noncomputable section
namespace ATGNotes.Modular
open Matrix Real

abbrev M := Matrix (Fin 2) (Fin 2) ℂ
def left (z : ℂ) : M := !![z,0;0,1]
def flow (z w : ℂ) (X : M) := left z * X * left w

theorem matrix_units (z w a b c d : ℂ) (hz : z*w=1) :
    flow z w !![a,b;c,d] = !![a,z*b;w*c,d] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [flow, left, Matrix.mul_apply, Fin.sum_univ_two]
  · linear_combination a*hz
  · ring

theorem fixed (z w a d : ℂ) (hz : z*w=1) :
    flow z w !![a,0;0,d] = !![a,0;0,d] := by
  simp [matrix_units z w _ _ _ _ hz]

theorem echo (p : ℝ) (z : ℂ) (hz : ‖z‖^2=1) :
    ‖(p:ℂ)*z+(1-p:ℂ)‖^2 = 1-p*(1-p)*‖z-1‖^2 := by
  simp only [Complex.sq_norm, Complex.normSq_apply, Complex.add_re, Complex.sub_re,
    Complex.add_im, Complex.sub_im, Complex.one_re, Complex.one_im, Complex.mul_re,
    Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im] at *
  linear_combination p*hz

theorem never_locked (q p : ℕ) (hq : 0 < q) :
    q*log 3 ≠ p*log 2 := by
  rw [← log_pow, ← log_pow]
  intro h
  have he : (3 : ℝ)^q = 2^p :=
    log_injOn_pos (show 0 < (3:ℝ)^q by positivity) (show 0 < (2:ℝ)^p by positivity) h
  have hn : (3:ℕ)^q = 2^p := by exact_mod_cast he
  have hd : 3 ∣ 2^p := hn ▸ dvd_pow_self 3 hq.ne'
  exact (by decide : ¬ (3:ℕ) ∣ 2) (Nat.prime_three.dvd_of_dvd_pow hd)

theorem window {y : ℝ} (h0 : 0 ≤ y) (h1 : y ≤ 1/2) :
    2*|sin (π*y)| ≤ 1 ↔ 6*y ≤ 1 := by
  have hp := Real.pi_pos
  have hy : π*y ∈ Set.Icc (-(π/2)) (π/2) :=
    ⟨by nlinarith, by nlinarith⟩
  have hc : π/6 ∈ Set.Icc (-(π/2)) (π/2) := ⟨by linarith,by linarith⟩
  have hr := strictMonoOn_sin.le_iff_le hy hc
  rw [sin_pi_div_six] at hr
  rw [abs_of_nonneg (sin_nonneg_of_nonneg_of_le_pi (by positivity) (by nlinarith))]
  constructor
  · intro h
    have ha := hr.mp (by linarith)
    nlinarith
  · intro h
    have ha := hr.mpr (by nlinarith)
    linarith

def Coherences (N : ℕ) (x : ℝ) : Prop :=
  ∀ k : ℕ, k ≤ N → 2*|sin (π*(k*x))| ≤ 1

theorem no_wrap (N : ℕ) {x : ℝ} (h0 : 0 ≤ x) (h1 : x ≤ 1/2) :
    Coherences N x ↔ 6*(N*x) ≤ 1 := by
  constructor
  · intro h
    induction N with
    | zero => norm_num
    | succ n ih =>
      have hx : 6*x ≤ 1 := (window h0 h1).mp (by simpa using h 1 (by omega))
      have hb := ih fun k hk => h k (by omega)
      apply (window (show (0:ℝ) ≤ (↑(n+1):ℝ)*x by positivity) ?_).mp (h (n+1) le_rfl)
      push_cast
      linarith
  · intro h k hk
    have ht : (k:ℝ)*x ≤ N*x :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast hk) h0
    exact (window (by positivity) (by linarith)).mpr (by linarith)

theorem echo_window (N : ℕ) {u : ℝ} (hu : 0 ≤ u) (hv : u ≤ 1) :
    (N*u ≤ 3/16 → 13/16 ≤ (1-u)^N) ∧
    (13/16 ≤ (1-u)^N → N*u ≤ 3/13) := by
  constructor
  · intro h
    have := one_add_mul_le_pow (a := -u) (by linarith) N
    rw [← sub_eq_add_neg] at this
    linarith
  · intro h
    have hi : ((1+u)*(1-u))^N ≤ 1 :=
      pow_le_one₀ (mul_nonneg (by positivity) (by linarith)) (by nlinarith)
    rw [mul_pow] at hi
    have hp := mul_le_mul (one_add_mul_le_pow (a := u) (by linarith) N) h
      (by norm_num) (by positivity)
    linarith

theorem echo_scale (N : ℕ) {x : ℝ} (h0 : 0 ≤ x) (h1 : x ≤ 1/2) :
    let P := (1 - (3:ℝ)/4 * sin (π*x)^2)^N
    (4*π^2*N*x^2 ≤ 1 → 13/16 ≤ P) ∧ (13/16 ≤ P → 13*N*x^2 ≤ 1) := by
  have hp := pi_pos
  have hl : 2*x ≤ sin (π*x) := by
    have h := Real.mul_le_sin (show 0 ≤ π*x by positivity) (by nlinarith)
    field_simp at h
    nlinarith
  have hs : (2*x)^2 ≤ sin (π*x)^2 := by nlinarith
  have hb : sin (π*x)^2 ≤ (π*x)^2 := by nlinarith [Real.sin_le (show 0 ≤ π*x by positivity)]
  have hh := echo_window N (show (0:ℝ) ≤ 3/4*sin (π*x)^2 by positivity)
    (by nlinarith [Real.sin_le_one (π*x)])
  constructor
  · intro h
    apply hh.1
    linarith [mul_le_mul_of_nonneg_left hb (Nat.cast_nonneg (α:=ℝ) N)]
  · intro h
    linarith [hh.2 h, mul_le_mul_of_nonneg_left hs (Nat.cast_nonneg (α:=ℝ) N)]

theorem inner_test {w c : ℝ} (hw : 0 ≤ w) (hc : 0 ≤ c) (h : w^2=1-c) :
    c/2 ≤ 1-w ∧ 1-w ≤ c := by
  have t : w ≤ 1 := by nlinarith
  constructor <;> nlinarith

end ATGNotes.Modular
