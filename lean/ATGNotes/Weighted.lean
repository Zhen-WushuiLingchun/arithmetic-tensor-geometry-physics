module

public import ATGNotes.Modular
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite statements for a weighted modular return. An index in a phase
test is one spin, repeated frequencies are allowed. The greedy comparison
instead indexes distinct classes and takes the spanning condition at each
level as hypothesis. No subspace theorem or physical input is asserted. -/
@[expose] public noncomputable section
namespace ATGNotes.Weighted
open Finset Real Module

variable {ι : Type*} {s t : Finset ι}

def Coherent (s : Finset ι) (x : ι → ℝ) : Prop :=
  ∀ t ⊆ s, 2*|sin (π*(∑ i ∈ t, x i))| ≤ 1

theorem threshold (x : ι → ℝ) (hx : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1/2) :
    Coherent s x ↔ 6*(∑ i ∈ s, x i) ≤ 1 := by
  classical
  constructor
  · intro hc
    induction s using Finset.induction_on with
    | empty => simp
    | @insert i s hi ih =>
      have hr := ih (fun a ha => hx a (mem_insert_of_mem ha))
        (fun u hu => hc u (hu.trans (subset_insert _ _)))
      have a := hx i (mem_insert_self _ _)
      have b := (Modular.window a.1 a.2).mp
        (by simpa using hc {i} (singleton_subset_iff.mpr (mem_insert_self _ _)))
      refine (Modular.window (sum_nonneg fun j hj => (hx j hj).1) ?_).mp (hc _ Subset.rfl)
      rw [sum_insert hi]
      linarith
  · intro h u hu
    have a : 0 ≤ ∑ i ∈ u, x i := sum_nonneg fun i hi => (hx i (hu hi)).1
    have b := sum_le_sum_of_subset_of_nonneg hu (fun i hi _ => (hx i hi).1)
    exact (Modular.window a (by linarith)).mpr (by linarith)

theorem product_bounds (u : ι → ℝ) (hu : ∀ i ∈ s, 0 ≤ u i ∧ u i ≤ 1) :
    1-(∑ i ∈ s, u i) ≤ ∏ i ∈ s, (1-u i) ∧
    (∏ i ∈ s, (1-u i))*(1+∑ i ∈ s, u i) ≤ 1 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    have hr := ih (fun a ha => hu a (mem_insert_of_mem ha))
    obtain ⟨h1,h2⟩ := hu i (mem_insert_self _ _)
    rw [sum_insert hi,prod_insert hi]
    have hs : 0 ≤ ∑ a ∈ s, u a := sum_nonneg fun a ha => (hu a (mem_insert_of_mem ha)).1
    have hw : 0 ≤ ∏ a ∈ s, (1-u a) :=
      prod_nonneg fun a ha => sub_nonneg.mpr (hu a (mem_insert_of_mem ha)).2
    constructor
    · linarith [mul_le_mul_of_nonneg_left hr.1 (sub_nonneg.mpr h2),mul_nonneg h1 hs]
    · have h : (1-u i)*(1+(u i+∑ a ∈ s, u a)) ≤ 1+∑ a ∈ s, u a := by
        nlinarith [mul_nonneg h1 hs]
      linarith only [hr.2,mul_le_mul_of_nonneg_left h hw]

theorem weight_sum (a : ι → ℝ) (ha : ∀ i ∈ s, 0 ≤ a i)
    (h : ∀ v : ℝ, #(t.filter fun i => v ≤ a i) ≤ #(s.filter fun i => v ≤ a i)) :
    (∑ i ∈ t, a i) ≤ ∑ i ∈ s, a i := by
  classical
  induction t using Finset.strongInductionOn generalizing s with
  | _ t ih =>
    by_cases ht : t.Nonempty
    · obtain ⟨j,hj,hmax⟩ := t.exists_max_image a ht
      have hj' : j ∈ t.filter (fun i => a j ≤ a i) := mem_filter.mpr ⟨hj,le_rfl⟩
      obtain ⟨i,hi⟩ := card_pos.mp ((card_pos.mpr ⟨j,hj'⟩).trans_le (h (a j)))
      obtain ⟨hi,hij⟩ := mem_filter.mp hi
      rw [← add_sum_erase t a hj,← add_sum_erase s a hi]
      refine add_le_add hij (ih (t.erase j) (erase_ssubset hj)
        (s:=s.erase i) (fun k hk => ha k (mem_of_mem_erase hk)) ?_)
      intro v
      by_cases hv : v ≤ a j
      · rw [filter_erase,filter_erase,
          card_erase_of_mem (mem_filter.mpr ⟨hj,hv⟩),
          card_erase_of_mem (mem_filter.mpr ⟨hi,hv.trans hij⟩)]
        exact Nat.sub_le_sub_right (h v) 1
      · rw [filter_eq_empty_iff.mpr (fun k hk he => hv (he.trans (hmax k (mem_of_mem_erase hk))))]
        simp
    · rw [not_nonempty_iff_eq_empty.mp ht, sum_empty]
      exact sum_nonneg ha

theorem span_count {V : Type*} [AddCommGroup V] [Module ℚ V] (v : ι → V)
    (hi : LinearIndepOn ℚ v t) (hs : ∀ i ∈ t, v i ∈ Submodule.span ℚ (v '' (s : Set ι))) :
    #t ≤ #s := by
  let f : t → V := fun i => v i
  let g : s → V := fun i => v i
  have he : v '' (s : Set ι) = Set.range g := by
    ext x
    constructor
    · rintro ⟨i,hi,rfl⟩
      exact ⟨⟨i,hi⟩,rfl⟩
    · rintro ⟨i,rfl⟩
      exact ⟨i,i.2,rfl⟩
  have hp : Submodule.span ℚ (Set.range f) ≤ Submodule.span ℚ (Set.range g) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i,rfl⟩
    rw [← he]
    exact hs i i.2
  have := Module.Finite.span_of_finite ℚ (Set.finite_range g)
  have hl : LinearIndependent ℚ f := hi.linearIndependent
  have hx : Fintype.card t ≤ Fintype.card s :=
    (finrank_span_eq_card hl).symm.le.trans
      ((Submodule.finrank_mono hp).trans (finrank_range_le_card g))
  simpa using hx

/-- A designated reference clock does not contribute to the weight. Any
scan which spans each prefix together with the reference is optimal. -/
theorem greedy [DecidableEq ι] {V : Type*} [AddCommGroup V] [Module ℚ V]
    (v : ι → V) (a : ι → ℝ) (j : ι) (js : j ∉ s) (jt : j ∉ t)
    (ha : ∀ i ∈ s, 0 ≤ a i)
    (hi : LinearIndepOn ℚ v (↑(insert j t) : Set ι))
    (hs : ∀ i ∈ t, v i ∈ Submodule.span ℚ
       (v '' (↑(insert j (s.filter (fun k => a i ≤ a k))) : Set ι))) :
    (∑ i ∈ t, a i) ≤ ∑ i ∈ s, a i := by
  apply weight_sum a ha
  intro y
  let S := s.filter (fun k => y ≤ a k)
  let T := t.filter (fun k => y ≤ a k)
  have h : #(insert j T) ≤ #(insert j S) := by
    apply span_count v
    · apply hi.mono
      exact coe_subset.mpr (insert_subset_insert j (filter_subset _ _))
    · intro i hi
      rcases mem_insert.mp hi with rfl|hi
      · exact Submodule.subset_span ⟨_,mem_insert_self _ _,rfl⟩
      obtain ⟨hit,hiy⟩ := mem_filter.mp hi
      refine Submodule.span_mono (Set.image_mono ?_) (hs i hit)
      refine coe_subset.mpr (insert_subset_insert j ?_)
      intro k hk
      exact mem_filter.mpr ⟨(mem_filter.mp hk).1,hiy.trans (mem_filter.mp hk).2⟩
  rw [card_insert_of_notMem (fun hj => jt (mem_filter.mp hj).1),
    card_insert_of_notMem (fun hj => js (mem_filter.mp hj).1)] at h
  exact Nat.le_of_succ_le_succ h

/-- On a cell around an integer of the fastest family, the sum at the
central integer is no greater than the value at a displaced time, provided
that the possible savings on the other terms are dominated by the cost. -/
theorem central {a b f g x y X Y u n m k : ℝ}
    (hn : 0 ≤ n) (hm : 0 ≤ m) (hu : 0 ≤ u)
    (hx : x ≤ X+f*u) (hy : y ≤ Y+g*u)
    (h : n*f+m*g ≤ k) (ha : a=n*x+m*y) (hb : b=n*X+m*Y+k*u) :
    a ≤ b := by
  linarith only [ha,hb,mul_le_mul_of_nonneg_left hx hn,
    mul_le_mul_of_nonneg_left hy hm,mul_le_mul_of_nonneg_right h hu]

theorem leading8 {d α u : ℝ} (ha : 0 ≤ α)
    (hu : 0 ≤ u) (he : u ≤ d) :
    8*|-d-α*u|+64*|d-(1-α)*u|+4096*u ≤ 1/6 ↔
    u ≤ (1/6-72*d)/(4032+72*α) := by
  rw [abs_of_nonpos (by nlinarith),abs_of_nonneg (by nlinarith),
    le_div_iff₀ (by positivity : 0 < 4032+72*α)]
  constructor <;> intro h <;> linarith

theorem echo (u : ι → ℝ) (hu : ∀ i ∈ s, 0 ≤ u i ∧ u i ≤ 1)
    {c : ℝ} (hc : 0 < c) :
    ((∑ i ∈ s, u i) ≤ 1-c → c ≤ ∏ i ∈ s, (1-u i)) ∧
    (c ≤ ∏ i ∈ s, (1-u i) → (∑ i ∈ s, u i) ≤ 1/c-1) := by
  obtain ⟨lo,hi⟩ := product_bounds u hu
  have hs : 0 ≤ ∑ i ∈ s, u i := sum_nonneg fun i h => (hu i h).1
  constructor
  · intro h
    linarith
  · intro h
    rw [le_sub_iff_add_le,le_div_iff₀ hc]
    linarith [mul_le_mul_of_nonneg_right h
      (show 0 ≤ 1+∑ i ∈ s, u i by linarith)]

/-- Product information from the external subspace input is applied before
taking a logarithm. In particular it is the sum of weights that enters. -/
theorem product_exponent (r a : ι → ℝ) (hr : ∀ i ∈ s, 0 ≤ r i)
    {ξ L Q D scale : ℝ}
    (hs : exp (-(1+ξ)*Q) < ∏ i ∈ s, r i)
    (hb : ∀ i ∈ s, r i ≤ exp (D-a i*(scale*L))) :
    (∑ i ∈ s, a i)*scale*L - #s*D < (1+ξ)*Q := by
  have hx := hs.trans_le (prod_le_prod₀ hr hb)
  rw [← exp_sum,exp_lt_exp,sum_sub_distrib,← sum_mul,
    sum_const,nsmul_eq_mul] at hx
  linarith

end ATGNotes.Weighted
