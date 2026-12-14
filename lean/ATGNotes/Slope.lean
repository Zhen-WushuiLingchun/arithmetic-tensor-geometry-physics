module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! The rectangular relay estimate. The squared singular values and the
two balanced marginals are finite inputs. No hypotheses on differentiability
or asymptotic regularity are needed for the pointwise upper estimate. -/
@[expose] public noncomputable section
namespace ATGNotes.Slope
open Finset

theorem tangent {u v : ℝ} (hu : 0 < u) (hv : 0 < v) :
    3 ≤ 1/(u*v)+u+v := by
  let s := (u+v)/2
  have hs : 0 < s := by unfold s; positivity
  have hk : u*v ≤ s^2 := by unfold s; nlinarith [sq_nonneg (u-v)]
  have e : 3-2*s ≤ 1/s^2 := by
    rw [le_div_iff₀ (by positivity : 0 < s^2)]
    nlinarith [mul_nonneg (sq_nonneg (s-1)) (show 0 ≤ 2*s+1 by linarith)]
  have f := e.trans (div_le_div_of_nonneg_left zero_le_one (mul_pos hu hv) hk)
  unfold s at f
  linarith

theorem local_bound {x y a b m w : ℝ} (hx : 0 < x) (hy : 0 < y) (ha : 0 < a)
    (hb : 0 < b) (hm : 0 < m) (hw : 0 ≤ w) :
    w*(3*m^2) ≤ (w/(x*y))*(a*b)+(w*x)*(m^3/a)+(w*y)*(m^3/b) := by
  have h := tangent (show 0 < m*x/a by positivity) (show 0 < m*y/b by positivity)
  calc
    _ = w*m^2*3 := by ring
    _ ≤ w*m^2*(1/(m*x/a*(m*y/b))+m*x/a+m*y/b) :=
      mul_le_mul_of_nonneg_left h (by positivity)
    _ = _ := by field_simp

theorem balanced {ι : Type} [Fintype ι] (x y : ι → ℝ) (w : ι → ι → ℝ)
    {a b m l : ℝ} (ha : 0 < a) (hb : 0 < b) (hm : 0 < m)
    (hcard : (Fintype.card ι : ℝ) = m)
    (hx : ∀ j, 0 < x j) (hy : ∀ i, 0 < y i) (hw : ∀ i j, 0 ≤ w i j)
    (sx : ∑ j, x j = a) (sy : ∑ i, y i = b)
    (row : ∀ i, ∑ j, w i j = l) (col : ∀ j, ∑ i, w i j = l) :
    m^2*(m*l) ≤ (∑ i, ∑ j, w i j/(x j*y i))*(a*b) := by
  have h : (∑ i, ∑ j, w i j*(3*m^2)) ≤ ∑ i, ∑ j,
      ((w i j/(x j*y i))*(a*b)+(w i j*x j)*(m^3/a)+(w i j*y i)*(m^3/b)) :=
    sum_le_sum fun i _ => sum_le_sum fun j _ =>
      local_bound (hx j) (hy i) ha hb hm (hw i j)
  have h0 : (∑ i, ∑ j, w i j) = m*l := by
    simp only [row,sum_const,card_univ,nsmul_eq_mul,hcard]
  have h1 : (∑ i, ∑ j, w i j*x j) = l*a := by
    rw [sum_comm]
    simp only [← sum_mul,col,← mul_sum,sx]
  have h2 : (∑ i, ∑ j, w i j*y i) = l*b := by
    simp only [← sum_mul,row,← mul_sum,sy]
  simp only [sum_add_distrib,← sum_mul] at h
  simp only [← sum_mul] at h2
  rw [h0,h1,h2] at h
  rw [show l*a*(m^3/a)=l*m^3 by field_simp,show l*b*(m^3/b)=l*m^3 by field_simp] at h
  linarith

/-- The direct finite-error inequality. The inputs are the norm estimates
from the Schur complement, the product estimate, and the triangle inequality.
Here d is the square root of the ambient dimension. -/
theorem cost {δ c L W H d g : ℝ}
    (hd : 0 ≤ δ) (hδ : δ < 1) (hc : 0 < c)
    (hW : 0 ≤ W) (hpos : 0 ≤ 1-δ*(1+1/c))
    (hL : (1-δ/(1-δ)/c)*L ≤ δ/(1-δ)) (hprod : g ≤ L*W)
    (htri : W ≤ H+d) :
    2*g*(1-δ*(1+1/c))-δ*d ≤ δ*(H+W) := by
  have hn : 0 < 1-δ := by linarith
  have k : (1-δ*(1+1/c))*L ≤ δ := by
    have h := mul_le_mul_of_nonneg_left hL hn.le
    rw [show (1-δ)*((1-δ/(1-δ)/c)*L)=(1-δ*(1+1/c))*L by field_simp; ring,
        show (1-δ)*(δ/(1-δ))=δ by field_simp] at h
    exact h
  linarith only [mul_le_mul_of_nonneg_right k hW,
    mul_le_mul_of_nonneg_right hprod hpos, mul_le_mul_of_nonneg_left htri hd]

/-- The same error bound b may be used for every output accepted at a given
tolerance, independently of how much smaller its true error is. -/
theorem rate {δ b c C d D g p ε : ℝ}
    (hδ : 0 ≤ δ) (hb : δ ≤ b) (hc : 0 < c) (hg : 0 ≤ g) (hd : 0 ≤ d)
    (hD : 0 ≤ D) (hp : 0 ≤ p) (he : 0 < ε) (heq : b^2=D*ε)
    (low : 2*g*(1-δ*(1+1/c))-δ*d ≤ δ*C)
    (pos : 0 < 2*g*(1-b*(1+1/c))-b*d)
    (success : p*C^2 ≤ D) :
    p/ε ≤ D^2/(2*g*(1-b*(1+1/c))-b*d)^2 := by
  have k : 2*g*(1-b*(1+1/c))-b*d ≤ δ*C := by
    linarith [mul_le_mul_of_nonneg_right hb (show 0 ≤ 2*g*(1+1/c)+d by positivity)]
  rw [div_le_div_iff₀ he (pow_pos pos 2)]
  calc
    _ ≤ p*(δ*C)^2 := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ pos.le k 2) hp
    _ = (p*C^2)*δ^2 := by ring
    _ ≤ D*b^2 := mul_le_mul success (pow_le_pow_left₀ hδ hb 2) (sq_nonneg _) hD
    _ = _ := by rw [heq]; ring

open Real Filter Topology

/-- Scaled norms for the explicit preparation, with v = 1/t. -/
def attained (D m k v : ℝ) :=
  (D+k*v^2)^2 / (k*(√((D-1)*v^2+m^2+k*v^4)+√(v^2+m^2))^2)

def ceiling (D g c b : ℝ) :=
  D^2/(2*g*(1-b*(1+1/c))-b*√D)^2

theorem attained_limit (D : ℝ) {m k : ℝ} (hm : 0 < m) (hk : 0 < k) :
    Tendsto (attained D m k) (𝓝 0) (𝓝 (D^2/(4*k*m^2))) := by
  have val : attained D m k 0 = D^2/(4*k*m^2) := by
    simp only [attained, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow,
      mul_zero, add_zero, zero_add, Real.sqrt_sq hm.le]
    ring
  rw [← val]
  change ContinuousAt (attained D m k) 0
  unfold attained
  fun_prop (disch := simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow,
    mul_zero, add_zero, zero_add, Real.sqrt_sq hm.le]; positivity)

theorem ceiling_limit (D c : ℝ) {m k : ℝ} (hm : 0 < m) (hk : 0 < k) :
    Tendsto (ceiling D (m*√k) c) (𝓝 0) (𝓝 (D^2/(4*k*m^2))) := by
  have val : ceiling D (m*√k) c 0 = D^2/(4*k*m^2) := by
    simp only [ceiling,zero_mul,sub_zero,mul_one,mul_pow,Real.sq_sqrt hk.le]
    ring
  rw [← val]
  change ContinuousAt (ceiling D (m*√k) c) 0
  unfold ceiling
  fun_prop (disch := simp only [zero_mul,sub_zero,mul_one]; positivity)

theorem squeeze {m n k c : ℝ} (hm : 0 < m) (hk : 0 < k) {v b p : ℕ → ℝ}
    (hv : Tendsto v atTop (𝓝 0)) (hb : Tendsto b atTop (𝓝 0))
    (hlo : ∀ᶠ i in atTop, attained (m*n) m k (v i) ≤ p i)
    (hhi : ∀ᶠ i in atTop, p i ≤ ceiling (m*n) (m*√k) c (b i)) :
    Tendsto p atTop (𝓝 (n^2/(4*k))) := by
  rw [show n^2/(4*k)=(m*n)^2/(4*k*m^2) by field_simp]
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le'
    ((attained_limit _ hm hk).comp hv) ((ceiling_limit _ _ hm hk).comp hb) hlo hhi

end ATGNotes.Slope
