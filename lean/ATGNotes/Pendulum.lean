module

public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Chapter 16. The complete-elliptic derivative rules are explicit
hypotheses. The identities for the Riccati numerators and for reducing
their contour integrals are algebraic, separate from the analytic
justification of deformation of cycles and termwise differentiation. -/
@[expose] public noncomputable section
namespace ATGNotes.Pendulum

def action (m K E : ℝ) : ℝ := 16*(E-(1-m)*K)

theorem slope {K E : ℝ → ℝ} {m : ℝ} (h : 0 < m) (hm : m < 1)
    (k : HasDerivAt K (E m/(2*m*(1-m))-K m/(2*m)) m)
    (e : HasDerivAt E ((E m-K m)/(2*m)) m) :
    HasDerivAt (fun x => action x (K x) (E x)) (8*K m) m := by
  have f := (e.fun_sub (((hasDerivAt_const m (1:ℝ)).fun_sub
    (hasDerivAt_id' m)).fun_mul k)).const_mul 16
  have hb : 0 < 1-m := sub_pos.mpr hm
  convert f using 1
  · rfl
  field_simp
  ring

theorem curvature {K E m : ℝ} (h : 0 < m) (hm : m < 1) :
    2*(E/(2*m*(1-m))-K/(2*m)) =
    action m K E / (4*(1-(2*m-1)^2)) := by
  have hb : 0 < 1-m := sub_pos.mpr hm
  have ht : 1-(2*m-1)^2=4*m*(1-m) := by ring
  rw [ht,action]
  field_simp
  ring

theorem wronskian {K E Kc Ec : ℝ} (m : ℝ)
    (leg : K*Ec + E*Kc - K*Kc = Real.pi/2) :
    action m K E * (-4*Kc) - action (1-m) Kc Ec * (4*K) = -32*Real.pi := by
  unfold action
  linear_combination -64*leg

/-- P₂ = d(p'/(4p²)+V'/(24p³)) - V''/(24p³),
where p' = -V'/p and p'' = -V''/p - (V')²/p³. -/
theorem exact_term (p v w : ℝ) (hp : p ≠ 0) :
    let a := -v/p
    let b := -w/p - v^2/p^3
    b/(4*p^2)-3*a^2/(8*p^3) =
      (b/(4*p^2)-a^2/(2*p^3))+(w/(24*p^3)-v*a/(8*p^4))-w/(24*p^3) := by
  dsimp
  field_simp
  ring

def q₂ (u c : ℝ) := c^2/8-c*u/2-5/8
def q₃ (u c : ℝ) := -c^2/8+5*c*u/4-u^2/2+15/8
def q₄ (u c : ℝ) :=
  (-25*c^4+456*c^3*u-560*c^2*u^2+890*c^2+64*c*u^3-872*c*u+448*u^2-1105)/128

theorem numerators (u c : ℝ) :
    let b := 2*(u+c)
    let s := 1-c^2
    q₂ u c = -(b*c/2+2*s/2+s/4)/2 ∧
    q₃ u c = -(-b*(c/4-u/2)+5*q₂ u c+q₂ u c)/2 ∧
    q₄ u c = -(b*(c*q₃ u c-s*(-c/4+5*u/4))+8*s*q₃ u c+
                s*q₃ u c+(q₂ u c)^2)/2 := by
  dsimp [q₂,q₃,q₄]
  exact ⟨by ring,by ring,by ring⟩

theorem coeff₁ (u p : ℝ) (hp : p ≠ 0) :
    -(q₂ u (p^2/2-u))/p^5 =
      -(1/p)/32-3*u*(-1/p^3)/8+5*(1-u^2)*(3/p^5)/24 := by
  unfold q₂
  field_simp
  ring

theorem coeff₂ (u p : ℝ) (hp : p ≠ 0) :
    q₄ u (p^2/2-u)/p^11 =
      25*(-1/p^3)/2048+139*u*(3/p^5)/768+
      (1039*u^2-445)*(-15/p^7)/3840-221*u*(1-u^2)*(105/p^9)/2240+
      221*(1-u^2)^2*(-945/p^11)/24192 := by
  unfold q₄
  field_simp
  ring

def pf (u : ℝ) (J : ℕ → ℝ) (k : ℕ) : Prop :=
  4*(1-u^2)*J (k+2) = 8*k*u*J (k+1) + (4*(k:ℝ)*((k:ℝ)-1)+1)*J k

theorem wkb₁ (u : ℝ) (J : ℕ → ℝ) (h : pf u J 1) :
    -J 1/32-3*u*J 2/8+5*(1-u^2)*J 3/24 = (2*u*J 2+J 1)/48 := by
  norm_num [pf] at h
  linear_combination 5/96*h

theorem wkb₂ (u : ℝ) (J : ℕ → ℝ)
    (h₂ : pf u J 2) (h₃ : pf u J 3) (h₄ : pf u J 4) :
    25*J 2/2048+139*u*J 3/768+(1039*u^2-445)*J 4/3840-
      221*u*(1-u^2)*J 5/2240+221*(1-u^2)^2*J 6/24192 =
      (28*u^2*J 4+120*u*J 3+75*J 2)/23040 := by
  norm_num [pf] at h₂ h₃ h₄
  linear_combination 221*(1-u^2)/96768*h₄ - 221*u/34560*h₃ - 55/55296*h₂

def a (B : ℝ) := -(B^2+1/4)/16
def b (B : ℝ) := -(B^3+3*B/4)/256
def c (B : ℝ) := -(5*B^4/2+17*B^2/4+9/32)/4096

theorem invert_bottom (B : ℝ) :
    a B + B^2/16+1/64=0 ∧
    b B + B*a B/8+3*B^3/256+5*B/1024=0 ∧
    c B + ((a B)^2+2*B*b B)/16+9*B^2*a B/256+25*B^4/8192+
       5*a B/1024+35*B^2/16384+17/131072=0 := by
  dsimp [a,b,c]
  exact ⟨by ring,by ring,by ring⟩

def d₁ (B : ℝ) := -B/8
def d₂ (B : ℝ) := -(3*B^2+3/4)/256
def d₃ (B : ℝ) := -(10*B^3+17*B/2)/4096

theorem differentiate (B : ℝ) :
    deriv a B=d₁ B ∧ deriv b B=d₂ B ∧ deriv c B=d₃ B := by
  have dn (f : ℝ → ℝ) : deriv (fun x => -f x) B = -deriv f B := deriv.neg
  unfold a b c d₁ d₂ d₃
  simp (disch := fun_prop) only [deriv_div_const,dn,deriv_fun_add,
    deriv_fun_mul,deriv_fun_pow,deriv_const,deriv_id'']
  norm_num
  repeat' first | apply And.intro | ring

def p₁ (B : ℝ) := d₁ B+8*d₂ B
def p₂ (B : ℝ) := d₂ B+8*d₁ B*d₂ B+4*d₃ B+32*(d₂ B)^2

theorem fluctuation (B : ℝ) :
    p₁ B = -(3*B^2+4*B+3/4)/32 ∧
    p₂ B = (144*B^4+64*B^3-312*B^2-176*B-87)/32768 := by
  dsimp [p₁,p₂,d₁,d₂,d₃]
  exact ⟨by ring,by ring⟩

theorem ground :
    p₁ (1/2)= -7/64 ∧ p₂ (1/2)= -59/8192 ∧
    8^2*p₂ (1/2)= -59/128 := by
  norm_num [p₁,p₂,d₁,d₂,d₃]

end ATGNotes.Pendulum
