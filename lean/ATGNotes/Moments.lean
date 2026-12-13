module

public import ATGNotes.Parameters
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Chapter 11. Minimal support under arithmetic restrictions on the
moments, conditional on their independence. The coefficients at all
fixed masses may be complex. No assumption of a fitted sign is needed. -/
@[expose] public noncomputable section
namespace ATGNotes.Moments
open Set Algebra AlgebraicIndependent Parameters

variable {K L : Type*} [Field K] [Field L] [Algebra K L]
variable {d n r : ℕ} {m : Fin d → L}

def agrees (m : Fin d → L) (x w : Fin n → L) :=
  ∀ k, m k = ∑ i, w i * x i ^ k.val

theorem fixed (h : LinearIndependent K m) (w : Fin n → L) (a : Fin n → K)
    (e : agrees m (algebraMap K L ∘ a) w) : d ≤ n := by
  have hs : ∀ k, m k ∈ Submodule.span K (range w) := by
    intro k
    rw [e k]
    refine Submodule.sum_mem _ fun i _ => ?_
    rw [Function.comp_apply, ← map_pow, mul_comm, ← Algebra.smul_def]
    exact Submodule.smul_mem _ _ (Submodule.subset_span (mem_range_self i))
  simpa using linear_count h w hs

theorem generated {x w : Fin n → L} {p : Fin r → L}
    (e : agrees m x w) (hp : ∀ i, x i ∈ adjoin K (range p)) (k : Fin d) :
    m k ∈ (matroid K L).closure (range (Sum.elim w p)) := by
  apply algebraic_reading
  rw [e k]
  refine Subalgebra.sum_mem _ (fun i _ => Subalgebra.mul_mem _
    (subset_adjoin ⟨Sum.inl i, rfl⟩) (Subalgebra.pow_mem _ ?_ _))
  refine adjoin_mono ?_ (hp i)
  rintro _ ⟨j,rfl⟩
  exact ⟨Sum.inr j, rfl⟩

theorem budget (h : AlgebraicIndependent K m) {x w : Fin n → L} {p : Fin r → L}
    (e : agrees m x w) (hp : ∀ i, x i ∈ adjoin K (range p)) : d ≤ n + r := by
  simpa using parameter_count h (generated e hp)

theorem mixed (h : AlgebraicIndependent K m) {x w : Fin n → L} {p : Fin r → L}
    (e : agrees m x w) (hp : ∀ i, (∃ a, x i = algebraMap K L a) ∨ x i ∈ range p) :
    d ≤ n + min r n := by
  have ha : ∀ i, x i ∈ adjoin K (range p) := by
    intro i
    rcases hp i with ⟨a,ha⟩ | hp
    · rw [ha]; exact Subalgebra.algebraMap_mem _ _
    · exact subset_adjoin hp
  have hb : ∀ i, x i ∈ adjoin K (range x) := fun i => subset_adjoin (mem_range_self i)
  have := budget h e ha
  have := budget h e hb
  omega

theorem even_parameters (h : AlgebraicIndependent K m) {x w : Fin n → L}
    (e : agrees m x w) (hd : d = 2*n) : AlgebraicIndependent K (Sum.elim w x) := by
  have hb : ∀ i, x i ∈ adjoin K (range x) := fun i => subset_adjoin (mem_range_self i)
  exact equality_case h (generated e hb) (by simp [hd, two_mul])

theorem scaled (h : AlgebraicIndependent K m) {w : Fin n → L}
    (a : Fin n → K) (t : L) (e : agrees m (fun i => algebraMap K L (a i) * t) w) :
    d ≤ n + 1 := by
  apply budget h (p := fun _ : Fin 1 => t) e
  intro i
  exact Subalgebra.mul_mem _ (Subalgebra.algebraMap_mem _ _) (subset_adjoin ⟨0,rfl⟩)

end ATGNotes.Moments
