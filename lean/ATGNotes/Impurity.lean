module

public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.Calculus.Deriv.Comp
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
public import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Research note on a single impurity in a rectangular lattice.
The upper boundary value of the clean resolvent, its elliptic representation
and the transport derivative are inputs. Local and trace readings are distinct.
No claim is made about the dc conductivity or the omitted central interval. -/
@[expose] public noncomputable section
namespace ATGNotes.Impurity
open Real Set

def green (A B : ℝ) : ℂ := ⟨A,-B⟩
def weight (A B V : ℝ) := (1-V*A)^2+V^2*B^2
def peak (A B : ℝ) := A/(A^2+B^2)
def width (A B : ℝ) := B/(A^2+B^2)
def turn (B' C : ℝ) := -B'/C

theorem weight_pos (A V : ℝ) {B : ℝ} (hp : 0 < B) : 0 < weight A B V := by
  by_cases h : V=0
  · simp [weight,h]
  unfold weight
  positivity

theorem local_reading (A B V : ℝ) :
    -(green A B/(1-(V:ℂ)*green A B)).im=B/weight A B V := by
  simp only [Complex.div_im, Complex.normSq_apply,green,Complex.sub_re,Complex.sub_im,
    Complex.mul_re,Complex.mul_im,Complex.ofReal_re,Complex.ofReal_im,
    Complex.one_re,Complex.one_im,weight]
  ring

theorem total_reading (A B V A' B' : ℝ) :
    -(-(V:ℂ)*green A' B'/(1-(V:ℂ)*green A B)).im =
      -V*(B'+V*(B*A'-A*B'))/weight A B V := by
  simp only [Complex.div_im, Complex.normSq_apply,green,Complex.sub_re,Complex.sub_im,
    Complex.neg_re,Complex.neg_im,Complex.mul_re,Complex.mul_im,
    Complex.ofReal_re,Complex.ofReal_im,Complex.one_re,Complex.one_im,weight]
  ring

theorem lineshape (A V : ℝ) {B : ℝ} (hp : 0 < B) :
    B/weight A B V = width A B / ((V-peak A B)^2+(width A B)^2) := by
  have q : 0 < A^2+B^2 := by positivity
  have h : (V-peak A B)^2+(width A B)^2 = weight A B V / (A^2+B^2) := by
    unfold peak width weight
    field_simp
    ring
  rw [h, width, div_div_div_cancel_right₀ q.ne']

theorem unique_peak (A V : ℝ) {B : ℝ} (hp : 0 < B) (hne : V ≠ peak A B) :
    B/weight A B V < B/weight A B (peak A B) := by
  rw [lineshape _ _ hp, lineshape _ _ hp, sub_self, zero_pow (by decide : 2≠0), zero_add]
  have h : 0 < width A B := by unfold width; positivity
  exact div_lt_div_of_pos_left h (by positivity)
    (lt_add_of_pos_left _ (sq_pos_of_ne_zero (sub_ne_zero.mpr hne)))

theorem half_width (A : ℝ) {B : ℝ} (hp : 0 < B) :
    2*(B/weight A B (peak A B + width A B)) = B/weight A B (peak A B) := by
  rw [lineshape _ _ hp, lineshape _ _ hp, add_sub_cancel_left, sub_self]
  have h : 0 < width A B := by unfold width; positivity
  norm_num
  rw [← two_mul]
  field_simp

theorem sign_change (A V B' : ℝ) {B C : ℝ} (hp : 0 < B) (hc : 0 < C) (hv : 0 < V) :
    let f := -V*(B'+V*C)/weight A B V
    (0 < f ↔ V < turn B' C) ∧ (f=0 ↔ V=turn B' C) ∧ (f < 0 ↔ turn B' C < V) := by
  have e : -V*(B'+V*C)/weight A B V = V*C/weight A B V * (turn B' C - V) := by
    rw [turn]
    field_simp
    ring
  have h := div_pos (mul_pos hv hc) (weight_pos A V hp)
  dsimp only
  rw [e]
  refine ⟨by simp [mul_pos_iff_of_pos_left h],
    by rw [mul_eq_zero,or_iff_right h.ne',sub_eq_zero]; exact eq_comm, ?_⟩
  rw [← mul_zero (V*C/weight A B V), mul_lt_mul_iff_right₀ h, sub_neg]

theorem compare_peak (A B A' B' : ℝ) (hp : 0 < B) (hc : 0 < B*A'-A*B') :
    turn B' (B*A'-A*B') - peak A B =
      -B*(A*A'+B*B')/((B*A'-A*B')*(A^2+B^2)) := by
  have q : 0 < A^2+B^2 := by positivity
  unfold turn peak
  have h := hc.ne'
  rw [eq_div_iff (mul_ne_zero h q.ne'), sub_mul, ← mul_assoc, div_mul_cancel₀ _ h,
    mul_comm (B*A'-A*B') (A^2+B^2), ← mul_assoc, div_mul_cancel₀ _ q.ne']
  ring

theorem recover_pair (A : ℝ) {B : ℝ} (hp : 0 < B) :
    peak (peak A B) (width A B) = A ∧ width (peak A B) (width A B) = B := by
  have q : 0 < A^2+B^2 := by positivity
  have w : (peak A B)^2+(width A B)^2=1/(A^2+B^2) := by
    unfold peak width
    field_simp
  change peak A B/((peak A B)^2+(width A B)^2)=A ∧
    width A B/((peak A B)^2+(width A B)^2)=B
  rw [w]
  unfold peak width
  constructor <;> field_simp

theorem centre {K s : ℝ} (hk : 0 < K) (hs : 0 < s) (Ec : ℝ)
    (leg : K*Ec+K*Ec-K*K=π/2) :
    let A := K/(2*π*s)
    peak A A=π*s/K ∧ width A A=π*s/K ∧
      4*s*(Ec-(1/2)*K)=π*s/K ∧ A/weight A A (peak A A)=2*A := by
  have hp := pi_pos
  have h : ∀ x : ℝ, 0 < x → peak x x=1/(2*x) := by
    intro x hx
    unfold peak
    rw [← two_mul]
    field_simp
  dsimp only
  have hA : 0 < K/(2*π*s) := by positivity
  have hh := h _ hA
  have hL : peak (K/(2*π*s)) (K/(2*π*s))=π*s/K := by rw [hh]; field_simp
  refine ⟨hL,hL,?_,?_⟩
  · field_simp
    linear_combination 4*leg
  · rw [hh,weight]
    generalize hA : K/(2*π*s) = a at *
    field_simp
    ring

/-- Wronskian in the outer half-band. v = dm / dx. -/
theorem response (K E Kc Ec : ℝ) {s m v : ℝ}
    (hs : 0 < s) (hm : 0 < m) (hm' : m < 1) (hv : 0 < v)
    (leg : K*Ec+E*Kc-K*Kc=π/2) :
    let A := K/(2*π*s)
    let B := Kc/(2*π*s)
    let A' := (E-(1-m)*K)/(2*m*(1-m))*v/(2*π*s)
    let B' := (m*Kc-Ec)/(2*m*(1-m))*v/(2*π*s)
    let C := B*A'-A*B'
    C=v/(16*π*s^2*m*(1-m)) ∧ 0 < C ∧ turn B' C=4*s*(Ec-m*Kc) := by
  dsimp only
  have hp := pi_pos
  have h1 : 0 < 1-m := by linarith
  have id : Kc/(2*π*s)*((E-(1-m)*K)/(2*m*(1-m))*v/(2*π*s))-
      K/(2*π*s)*((m*Kc-Ec)/(2*m*(1-m))*v/(2*π*s)) =
        v/(16*π*s^2*m*(1-m)) := by
    field_simp
    linear_combination 16 * leg
  rw [id]
  refine ⟨rfl,by positivity,?_⟩
  unfold turn
  field_simp
  ring

def threshold (s : ℝ) (Kc Ec : ℝ → ℝ) (m : ℝ) := 4*s*(Ec m-m*Kc m)

theorem change_parameter (Kc Ec : ℝ → ℝ) {m : ℝ} (s : ℝ) (hm : 0<m) (ht : m<1)
    (dK : HasDerivAt Kc ((m*Kc m-Ec m)/(2*m*(1-m))) m)
    (dE : HasDerivAt Ec ((Kc m-Ec m)/(2*(1-m))) m) :
    HasDerivAt (threshold s Kc Ec) (-2*s*Kc m) m := by
  have h1 : 0 < 1-m := by linarith
  have h := (dE.fun_sub ((hasDerivAt_id' m).fun_mul dK)).const_mul (4*s)
  convert h using 1
  · rfl
  field_simp
  ring

theorem velocity (Kc Ec m : ℝ → ℝ) {s : ℝ} (hs : 0 < s) (x : ℝ)
    (hm : HasDerivAt m (x/(8*s^2)) x)
    (h : HasDerivAt (threshold s Kc Ec) (-2*s*Kc (m x)) (m x)) :
    HasDerivAt (threshold s Kc Ec ∘ m)
      (-π^2/2*x*(Kc (m x)/(2*π^2*s))) x := by
  have hp := pi_pos
  convert HasDerivAt.comp x h hm using 1
  field_simp
  ring

/-- Equal derivatives and the zero at the band edge suffice. Continuity
at the edge is required, but there is no derivative assumption there. -/
theorem transport {Z Φ ρ : ℝ → ℝ} {x edge : ℝ} (hx : x < edge)
    (cz : ContinuousOn Z (Icc x edge)) (cp : ContinuousOn Φ (Icc x edge))
    (hz : Z edge = 0) (hp : Φ edge = 0)
    (dz : ∀ y ∈ Ioo x edge, HasDerivAt Z (-π^2/2*y*ρ y) y)
    (dp : ∀ y ∈ Ioo x edge, HasDerivAt Φ (-y*ρ y) y) :
    Z x = π^2/2*Φ x := by
  let f (y : ℝ) := Z y - π^2/2*Φ y
  have h : ∀ y ∈ Ioo x edge, HasDerivAt f 0 y := by
    intro y hy
    convert (dz y hy).fun_sub ((dp y hy).const_mul (π^2/2)) using 1
    ring
  obtain ⟨y,hy,q⟩ := exists_hasDerivAt_eq_slope f (fun _ => 0) hx
    (cz.sub (continuousOn_const.mul cp)) h
  have e := (div_eq_zero_iff.mp q.symm).resolve_right (sub_ne_zero.mpr hx.ne')
  simp only [f,hz,hp,mul_zero,sub_zero,zero_sub,neg_eq_zero,sub_eq_zero] at e
  exact e

/-- The midpoint test needs the monotonicity of K K' only. -/
theorem compare_half {f : ℝ → ℝ} (h : StrictMonoOn f (Ioo 0 1))
    {m : ℝ} (hm : 0 < m) (ht : m < 1) :
    (f m - f (1-m) < 0 ↔ m < 1/2) ∧
    (f m - f (1-m) = 0 ↔ m = 1/2) ∧
    (0 < f m - f (1-m) ↔ 1/2 < m) := by
  have hm' : m ∈ Ioo (0:ℝ) 1 := ⟨hm,ht⟩
  have hn' : 1-m ∈ Ioo (0:ℝ) 1 := ⟨by linarith,by linarith⟩
  rw [sub_neg,sub_eq_zero,sub_pos,h.lt_iff_lt hm' hn',h.eq_iff_eq hm' hn',
    h.lt_iff_lt hn' hm']
  exact ⟨by constructor <;> intro <;> linarith, by constructor <;> intro <;> linarith,
    by constructor <;> intro <;> linarith⟩

end ATGNotes.Impurity
