module

public import ATGNotes.Lift
public import Mathlib.Data.Fintype.Powerset
public import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! The three-way matching. Counts balanced square walks using the diagonal
directions, checks two-body kinematics, a quartic change of variables,
and the parameter and response of the equal-mass phase-space integral. -/
@[expose] public noncomputable section
namespace ATGNotes.Matching

section Walk
def ticks {n : ℕ} (p : Fin n → Bool) : Finset (Fin n) := Finset.univ.filter (fun i => p i)

abbrev Half (n : ℕ) := {s : Finset (Fin (2*n)) // s.card = n}
abbrev Loop (n : ℕ) := { p : Fin (2*n) → Bool × Bool //
  (ticks fun i => (p i).1).card = n ∧ (ticks fun i => (p i).2).card = n }

theorem invert {n : ℕ} (s : Finset (Fin n)) :
    ticks (fun i => decide (i ∈ s)) = s := by
  ext i
  simp [ticks]

def read (n : ℕ) : Loop n ≃ Half n × Half n where
  toFun p := (⟨_,p.property.1⟩, ⟨_,p.property.2⟩)
  invFun v := ⟨fun i => (decide (i ∈ v.1.val), decide (i ∈ v.2.val)), by
    dsimp
    rw [invert, invert]
    exact ⟨v.1.property, v.2.property⟩⟩
  left_inv p := by
    apply Subtype.ext
    funext i
    simp [ticks]
  right_inv v := by
    apply Prod.ext <;> apply Subtype.ext <;> exact invert _

theorem steps (n : ℕ) : Fintype.card (Loop n) = (Nat.choose (2*n) n)^2 := by
  rw [Fintype.card_congr (read n)]
  simp [Half, sq]

theorem closed (x y : ℤ) : x+y = 0 ∧ x-y = 0 ↔ x=0 ∧ y=0 := by omega
end Walk

def kallen (t u v : ℝ) := (t-u-v)^2-4*u*v

theorem momentum {w e f q u v : ℝ}
    (hs : e+f=w) (ha : e^2-q^2=u) (hb : f^2-q^2=v) :
    kallen (w^2) u v = 4*w^2*q^2 := by
  rw [← hs, ← ha, ← hb]
  unfold kallen
  ring

theorem four_points (w u : ℝ) :
    kallen (w^2) u 1 * kallen u 1 1 =
      u*(u-4)*((w-1)^2-u)*((w+1)^2-u) := by unfold kallen; ring

theorem substitution (a b r : ℝ) (ha : a ≠ 0) (hb : b-4 ≠ 0)
    (hd : 1-(a-4)/a*r ≠ 0) :
    let c := (a-4)/a
    let m := b*(a-4)/(a*(b-4))
    let u := 4/(1-c*r)
    u-4 = 4*c*r/(1-c*r) ∧ a-u=(a-4)*(1-r)/(1-c*r) ∧
      b-u=(b-4)*(1-m*r)/(1-c*r) := by
  dsimp only
  refine ⟨(eq_div_iff hd).mpr ?_, (eq_div_iff hd).mpr ?_, (eq_div_iff hd).mpr ?_⟩
  all_goals rw [sub_mul, div_mul_cancel₀ _ hd]
  all_goals field_simp
  all_goals ring

def param (w : ℝ) := (w+1)^3*(w-3)/((w-1)^3*(w+3))

theorem parameters (w : ℝ) (hw : 3 < w) :
    (w+1)^2*((w-1)^2-4)/((w-1)^2*((w+1)^2-4)) = param w ∧
    1 - param w = 16*w/((w-1)^3*(w+3)) := by
  have h : 0 < w-1 := by linarith
  have h' : 0 < w+3 := by linarith
  have h'' : 0 < (w+1)^2-4 := by nlinarith
  unfold param
  constructor <;> field_simp <;> ring

theorem dparam (w : ℝ) (hw : 3 < w) :
    HasDerivAt param (48 * param w / ((w^2-1)*(w^2-9))) w := by
  have p : 0 < w-1 := by linarith
  have q : 0 < w+3 := by linarith
  have r : 0 < w^2-1 := by nlinarith
  have s : 0 < w^2-9 := by nlinarith
  have i := hasDerivAt_id' w
  have a := ((i.add_const 1).fun_pow 3).fun_mul (i.sub_const 3)
  have b := ((i.sub_const 1).fun_pow 3).fun_mul (i.add_const 3)
  convert a.fun_div b (by dsimp; positivity) using 1
  · rfl
  unfold param
  norm_num
  field_simp
  ring

theorem at_four :
    param 4 = 125/189 ∧
    (48 * param 4 / ((4^2-1)*(4^2-9)))/(2*4) = 50/1323 ∧
    ((3:ℝ)/(4-1)+1/(4+3))/(4*4) = 1/14 := by
  norm_num [param]

theorem response {p s l v a b : ℝ} (hs : s ≠ 0) (hv : v ≠ 0)
    (h₁ : a=2*s*p) (p' : ℝ) (h₂ : 2*s*(p'+l*p)=v*b) :
    p=a/(2*s) ∧ b=2*s*(p'+l*p)/v := by
  constructor
  · field_simp
    linarith
  · field_simp
    linarith

end ATGNotes.Matching
