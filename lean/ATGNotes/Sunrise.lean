module

public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Calculus.Deriv.Inv
public import Mathlib.Analysis.RCLike.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Chapter 15. A divergence certificate on both the positive quadrant and
the complex torus. The integration and the decay estimates are in the text. -/
@[expose] public noncomputable section
namespace ATGNotes.Sunrise
open Filter Topology
variable {K : Type*} [RCLike K]

def H (h : K) := h*(h+1)*(h-8)
def den (h x y : K) := (1+x)*(1+y)*(x+y)-h*x*y
def core (x y : K) := x^2+x*(1+y)^2+y^2
def num (h x y : K) := -y*(x^2-1)*core x y -
    h*(x-1)*(2*x*y+x+y^2+2*y)*x*y/2
def flux (h x y : K) := num h x y / (den h x y)^2
def kernel (h x y : K) := x*y / den h x y

theorem kernel_deriv {h x y : K} (hne : den h x y ≠ 0) :
    deriv (fun a => kernel a x y) h = (x*y)^2/(den h x y)^2 := by
  unfold kernel
  rw [deriv_fun_div (d:=fun a => den a x y) (by fun_prop) (by unfold den; fun_prop) hne]
  simp (disch := fun_prop) only [den,deriv_fun_sub,deriv_fun_mul,deriv_const,deriv_id'']
  ring

theorem dH (h : K) :
    deriv H h = 3*h^2-14*h-8 := by
  unfold H
  simp (disch := fun_prop) only [deriv_fun_mul,deriv_fun_add,deriv_fun_sub,deriv_const,deriv_id'']
  ring

def numX (h x y : K) :=
  -y*(2*x*core x y+(x^2-1)*(2*x+(1+y)^2)) -
  h*y*((2*x-1)*(2*x*y+x+y^2+2*y)+x*(x-1)*(2*y+1))/2

theorem dnum (h x y : K) :
    deriv (fun a => num h a y) x = numX h x y := by
  unfold num numX core
  simp (disch := fun_prop) only [deriv_fun_mul,deriv_fun_add,deriv_fun_sub,
    deriv_fun_pow,deriv_div_const,deriv_const,deriv_id'']
  norm_num
  ring

def denX (h x y : K) := (1+y)*(1+2*x+y)-h*y

theorem dden (h x y : K) :
    deriv (fun a => den h a y) x = denX h x y := by
  have sa : deriv (HAdd.hAdd (1:K)) x = 1 := by
    simp
  have sm : deriv (HMul.hMul h) x = h := by
    simp
  unfold den denX
  simp (disch := fun_prop) only [deriv_fun_mul,deriv_fun_add,deriv_fun_sub,deriv_const,deriv_id'',sa,sm]
  ring

theorem dflux {h x y : K} (hne : den h x y ≠ 0) :
    deriv (fun a => flux h a y) x =
     (numX h x y * den h x y - 2*num h x y * denX h x y) / (den h x y)^3 := by
  unfold flux
  rw [deriv_fun_div (d:=fun a => den h a y ^ 2) (by unfold num core; fun_prop) (by unfold den; fun_prop)
    (pow_ne_zero _ hne),dnum,deriv_fun_pow (by unfold den; fun_prop),dden]
  norm_num
  field_simp

theorem dalternate {h x y : K} (hne : den h x y ≠ 0) :
    deriv (fun a => H a * deriv (fun b => kernel b x y) a) h =
    ((3*h^2-14*h-8)*(x*y)^2*den h x y+2*H h*(x*y)^3)/(den h x y)^3 := by
  have near : (fun a => H a * deriv (fun b => kernel b x y) a) =ᶠ[𝓝 h]
      fun a => H a * ((x*y)^2/(den a x y)^2) := by
    have c : ContinuousAt (fun a => den a x y) h := by unfold den; fun_prop
    filter_upwards [c.eventually_ne hne] with a ha
    rw [kernel_deriv ha]
  rw [near.deriv_eq]
  have hh : DifferentiableAt K (fun a => den a x y) h := by unfold den; fun_prop
  rw [deriv_fun_mul (by unfold H; fun_prop) (by fun_prop (disch := exact pow_ne_zero _ hne)),
    dH,deriv_fun_div (d:=fun a => den a x y ^ 2) (by fun_prop) (by fun_prop)
      (pow_ne_zero _ hne),deriv_fun_pow hh]
  have hde : deriv (fun a => den a x y) h = -x*y := by
    simp (disch := fun_prop) only [den,deriv_fun_sub,deriv_fun_mul,deriv_const,deriv_id'']
    ring
  rw [hde,deriv_const]
  norm_num
  field_simp

set_option maxHeartbeats 1500000 in
theorem divergence {h x y : K} (hne : den h x y ≠ 0) :
    deriv (fun a => H a * deriv (fun b => kernel b x y) a) h + (h-2)*kernel h x y =
      x * deriv (fun a => flux h a y) x + y * deriv (fun a => flux h a x) y := by
  have symm : den h y x = den h x y := by unfold den; ring
  have hne' : den h y x ≠ 0 := symm.symm ▸ hne
  rw [dalternate hne,dflux hne,dflux hne',symm,kernel]
  field_simp
  unfold numX denX num den core H
  ring

theorem bottom (h x : K) : flux h 1 x = 0 := by simp [flux,num]

def peak (x : K) := x/(1+x)^2

theorem two_ends {x y : K} (hx : 1+x ≠ 0) (hy : 1+y ≠ 0)
    (h : x+y ≠ 0) (h₀ : y ≠ 0) :
    flux 0 x y = -(x-1)/(x+1) *
      (peak y + peak (x/y) - 2*peak y*peak (x/y)) := by
  have r : peak (x/y) = (x*y)/(x+y)^2 := by
    have a : 1+x/y = (x+y)/y := by field_simp; ring
    rw [peak,a]
    field_simp
  have h₁ : x+1 ≠ 0 := add_comm (1:K) x ▸ hx
  rw [r]
  simp only [flux,den,num,peak,core,zero_mul,sub_zero,zero_div]
  field_simp
  ring

theorem flux_limit {e f b : ℕ → ℝ} (he : Tendsto e atTop (𝓝 0))
    (hf : Tendsto f atTop (𝓝 1)) (hb : Tendsto b atTop (𝓝 (1/2))) :
    Tendsto (fun n => 6*(-f n*(b n+b n)+e n)) atTop (𝓝 (-6)) := by
  convert ((hf.neg.mul (hb.add hb)).add he).const_mul 6 using 2
  norm_num

end ATGNotes.Sunrise
