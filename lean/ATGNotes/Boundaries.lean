module

public import ATGNotes.ChapterOne
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FinCases

/-! Chapter 15. Relative exactness and well-definedness expressed with
representatives, without choosing bases in any of the three chain groups. -/
@[expose] public noncomputable section
namespace ATGNotes.Boundaries

def ends {R : Type*} [AddCommGroup R] (a b c : R) := (c-a, a-b, b-c)

theorem cycle_iff {R : Type*} [AddCommGroup R] (a b c : R) :
    ends a b c = (0,0,0) ↔ ∃ t, a=t ∧ b=t ∧ c=t := by
  simp only [ends, Prod.mk.injEq, sub_eq_zero]
  constructor
  · rintro ⟨h,i,j⟩
    exact ⟨a,rfl,i.symm,h⟩
  · rintro ⟨t,rfl,rfl,rfl⟩
    exact ⟨rfl,rfl,rfl⟩

theorem kill_torsion (x : ℚ) : ∃ y : ℚ, 2*y=x := by
  exact ⟨x/2, by ring⟩

theorem integer_kernel (x : ℤ) : 2*x = 0 ↔ x = 0 := by simp

theorem integer_image (x : ℤ) : (∃ y, 2*y = x) ↔ x % 2 = 0 := by
  constructor
  · rintro ⟨y,rfl⟩
    omega
  · intro h
    exact ⟨x / 2,by omega⟩

theorem mod2_kernel (x : ZMod 2) : 2*x = 0 := by decide +revert
theorem mod3_kernel (x : ZMod 3) : 2*x = 0 ↔ x = 0 := by decide +revert
theorem mod4_kernel (x : ZMod 4) : 2*x = 0 ↔ x = 0 ∨ x = 2 := by decide +revert

section Relative
variable {U V W : Type*} [AddCommGroup U] [AddCommGroup V] [AddCommGroup W]
variable (d : V →+ U) (D : W →+ V) (A : AddSubgroup V)
    (dd : ∀ w, d (D w) = 0)
include dd

/-- Changing a relative representative adds an A-boundary to the endpoints. -/
theorem endpoints (x y : V) (h : ∃ a ∈ A, ∃ w, y-x = a + D w) :
    ∃ a ∈ A, d y - d x = d a := by
  obtain ⟨a,ha,w,hw⟩ := h
  exact ⟨a,ha,by rw [← map_sub,hw,map_add,dd,add_zero]⟩

/-- At H₁(A), for z in A with d z = 0. The witness w has boundary in A. -/
theorem at_subspace (z : V) (hz : z ∈ A) (C : AddSubgroup W) :
    (∃ w, z = D w) ↔ (∃ w, D w ∈ A ∧ d (D w) = 0 ∧ ∃ c ∈ C, z - D w = D c) := by
  constructor
  · rintro ⟨w,rfl⟩
    exact ⟨w,hz,dd w,0,C.zero_mem,by rw [sub_self,map_zero]⟩
  · rintro ⟨w,_,_,c,_,h⟩
    exact ⟨c+w, by rw [map_add,← h,sub_add_cancel]⟩

theorem at_absolute (z : V) (hz : d z = 0) :
    (∃ a ∈ A, ∃ w, z = a + D w) ↔
    (∃ a ∈ A, d a = 0 ∧ ∃ w, z-a = D w) := by
  constructor
  · rintro ⟨a,ha,w,h⟩
    rw [h,map_add,dd,add_zero] at hz
    exact ⟨a,ha,hz,w,by rw [h,add_sub_cancel_left]⟩
  · rintro ⟨a,ha,_,w,h⟩
    exact ⟨a,ha,w,by rw [← h]; abel⟩

theorem at_relative (z : V) :
    (∃ a ∈ A, d z = d a) ↔
    (∃ x, d x = 0 ∧ ∃ a ∈ A, ∃ w, z - x = a + D w) := by
  constructor
  · rintro ⟨a,ha,h⟩
    refine ⟨z-a,by rw [map_sub,h,sub_self],a,ha,0,?_⟩
    rw [map_zero,add_zero,sub_sub_cancel]
  · rintro ⟨x,hx,h⟩
    obtain ⟨a,ha,he⟩ := endpoints d D A dd x z h
    exact ⟨a,ha,by rwa [hx,sub_zero] at he⟩

omit dd in
theorem at_zero (B : AddSubgroup U) (p : U) (hp : p ∈ B) (A : AddSubgroup V) :
    (∃ z, p = d z) ↔ (∃ z, d z ∈ B ∧ ∃ a ∈ A, p - d z = d a) := by
  constructor
  · rintro ⟨z,rfl⟩
    exact ⟨z,hp,0,A.zero_mem,by rw [sub_self,map_zero]⟩
  · rintro ⟨z,_,a,_,h⟩
    exact ⟨a+z, by rw [map_add,← h,sub_add_cancel]⟩
end Relative

end ATGNotes.Boundaries
