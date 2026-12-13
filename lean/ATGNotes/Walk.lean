module

public import ATGNotes.Seven
public import Mathlib.LinearAlgebra.Matrix.Adjugate
public import Mathlib.LinearAlgebra.Matrix.ConjTranspose
public import Mathlib.LinearAlgebra.Matrix.Trace
public import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! Local walk readout, comparison and the seven-site detuning.
No subspace theorem or algebraic independence statement is assumed here. -/
@[expose] public noncomputable section
namespace ATGNotes.Walk
open Matrix
open scoped Matrix

abbrev M := Matrix (Fin 2) (Fin 2) ℂ

def coin (c s : ℂ) : M := !![c,s;s,-c]
def block (c s z w : ℂ) : M := !![z*c,z*s;w*s,-w*c]

theorem square (c s : ℂ) :
    coin c s * coin c s = (c^2+s^2) • (1 : M) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [coin, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem invariants (c s z w : ℂ) (hc : c^2+s^2=1) (hz : z*w=1) :
    (block c s z w).det = -1 ∧ (block c s z w).trace = c*(z-w) ∧
      (coin c s * block c s z w).trace = z+w := by
  simp only [block, coin, det_fin_two, trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two]
  simp
  constructor
  · calc
      _ = -(z*w)*(c^2+s^2) := by ring
      _ = _ := by rw [hc,hz]; ring
  · constructor
    · ring
    · calc
        _ = (z+w)*(c^2+s^2) := by ring
        _ = _ := by rw [hc,mul_one]

theorem su (V : M) (h : Vᴴ * V = 1) (hd : V.det = 1) :
    V + Vᴴ = V.trace • (1 : M) := by
  have hm : V * V.adjugate = 1 := by rw [mul_adjugate, hd, one_smul]
  have hv : Vᴴ = V.adjugate := by
    calc
      _ = Vᴴ * (V * V.adjugate) := by rw [hm, Matrix.mul_one]
      _ = _ := by rw [← Matrix.mul_assoc, h, Matrix.one_mul]
  rw [hv,adjugate_fin_two,trace_fin_two]
  ext i j
  fin_cases i <;> fin_cases j <;> simp
  ring

theorem pair (X Y : M) (hx : Xᴴ*X=1) (hx' : X*Xᴴ=1) (hy : Yᴴ*Y=1)
    (hd : (Xᴴ*Y).det=1) :
    (X-Y)ᴴ*(X-Y) = (2-(Xᴴ*Y).trace) • (1 : M) := by
  have h : (Xᴴ*Y)ᴴ*(Xᴴ*Y) = 1 := by
    rw [conjTranspose_mul, conjTranspose_conjTranspose, Matrix.mul_assoc,
        ← Matrix.mul_assoc X, hx', Matrix.one_mul, hy]
  have e := su (Xᴴ*Y) h hd
  rw [conjTranspose_mul, conjTranspose_conjTranspose] at e
  rw [conjTranspose_sub, Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, hx, hy,
      sub_smul, ← e, two_smul ℂ]
  abel

theorem compare {L D p δ : ℝ} (hp : 0 < p) (hD : 0 ≤ D)
    (low : 2*D^2/p^2 ≤ L) (high : L ≤ D^2) :
    (L ≤ δ → D ≤ p*Real.sqrt (δ/2)) ∧
    (0 ≤ δ → D ≤ Real.sqrt δ → L ≤ δ) := by
  constructor
  · intro he
    have h := (div_le_iff₀ (show 0 < p^2 by positivity)).mp (low.trans he)
    have hδ : 0 ≤ δ := by nlinarith [show 0 ≤ 2*D^2/p^2 by positivity]
    have hw : (p*Real.sqrt (δ/2))^2 = p^2*(δ/2) := by
      rw [mul_pow, Real.sq_sqrt (by positivity)]
    nlinarith [show 0 ≤ p*Real.sqrt (δ/2) by positivity]
  · intro hδ h
    nlinarith [Real.sq_sqrt hδ]

def detune (n : ℤ) := (6*n+1)^3-(6*n+1)^2*n-2*(6*n+1)*n^2+n^3
def param (j : ℤ) := 169*(7*j+1)-1

theorem seven_divides (j : ℤ) : 7 ∣ param j := by
  exact ⟨169*j+24, by unfold param; ring⟩

theorem thirteen_once (j : ℤ) : (detune (param j) : ZMod 169) = 78 := by
  unfold detune param
  push_cast
  rw [show (169:ZMod 169)=0 by decide, zero_mul]
  decide

theorem test_four_ninths : detune 1 = 281 := by decide

end ATGNotes.Walk
