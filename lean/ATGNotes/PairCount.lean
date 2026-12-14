module

public import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
public import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
public import Mathlib.Data.Finset.Prod
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Rectangular relay construction. The large entries of the switched
term form a matching: no column is used twice and no target is a source.
The number of inexpensive directions is the sum of the staircase. -/
@[expose] public section
namespace ATGNotes.PairCount
open Finset

def box (m r : ℕ) := range m ×ˢ range (m+r)
def large (m r : ℕ) := (box m r).filter fun p => p.1/r < p.2/r
def small (m r : ℕ) := (box m r).filter fun p => p.2/r ≤ p.1/r
def target (r : ℕ) (p : ℕ × ℕ) := (p.2-r,p.1)
def count (m r : ℕ) := ∑ i ∈ range m, (i/r+1)*r

variable {m r i j : ℕ}

theorem source (h : i/r < j/r) : r ≤ j := by
  by_contra! ht
  rw [Nat.div_eq_of_lt ht] at h
  exact Nat.not_lt_zero _ h

theorem into (hr : 0 < r) : Set.MapsTo (target r) (large m r) (small m r) := by
  rintro ⟨i,j⟩ h
  simp only [large,small,box,target,mem_coe,mem_filter,mem_product,mem_range] at *
  have hs := source h.2
  have ht := Nat.add_div_right (j-r) hr
  rw [Nat.sub_add_cancel hs] at ht
  exact ⟨⟨by omega,by omega⟩,by omega⟩

theorem injective : Set.InjOn (target r) (large m r) := by
  rintro ⟨i,j⟩ h ⟨u,v⟩ g e
  simp only [large,mem_coe,mem_filter,target,Prod.mk.injEq] at *
  have hj := source h.2
  have hv := source g.2
  exact ⟨e.2,by omega⟩

theorem disjoint (hr : 0 < r) :
    Disjoint (large m r) ((large m r).image (target r)) := by
  rw [Finset.disjoint_left]
  intro p hp h
  obtain ⟨q,hq,rfl⟩ := mem_image.mp h
  have hx : target r q ∈ small m r := into hr hq
  exact not_lt.mpr (mem_filter.mp hx).2 (mem_filter.mp hp).2

theorem row (hr : 0 < r) (hi : i < m) :
    (range (m+r)).filter (fun j => j/r ≤ i/r) = range ((i/r+1)*r) := by
  ext j
  rw [mem_filter,mem_range,mem_range,← Nat.div_lt_iff_lt_mul hr]
  have e : (i/r+1)*r ≤ m+r := by
    rw [add_mul,one_mul]
    exact Nat.add_le_add_right (le_trans (Nat.div_mul_le_self i r) hi.le) r
  constructor
  · exact fun h => Nat.lt_succ_of_le h.2
  · intro h
    exact ⟨lt_of_lt_of_le ((Nat.div_lt_iff_lt_mul hr).mp h) e,Nat.le_of_lt_succ h⟩

theorem small_card (m : ℕ) (hr : 0 < r) : #(small m r) = count m r := by
  unfold small box count
  rw [card_filter, sum_product]
  apply sum_congr rfl
  intro i hi
  rw [← card_filter, row hr (mem_range.mp hi),card_range]

theorem split (m : ℕ) (hr : 0 < r) : #(large m r)+count m r=m*(m+r) := by
  rw [← small_card m hr]
  unfold large small
  simp only [← not_lt]
  rw [card_filter_add_card_filter_not]
  simp [box]

theorem short (hs : m < r) : count m r=m*r := by
  unfold count
  calc
    _ = ∑ _ ∈ range m, r := sum_congr rfl fun i h => by
          rw [Nat.div_eq_of_lt ((mem_range.mp h).trans hs),zero_add,one_mul]
    _ = _ := by simp

theorem add_strip (m : ℕ) (hr : 0 < r) : count (r+m) r = r*(r+m)+count m r := by
  unfold count
  rw [sum_range_add]
  have h : (∑ i ∈ range r, (i/r+1)*r)=r*r := by
    calc
      _ = ∑ _ ∈ range r, r := sum_congr rfl fun i hi => by
        rw [Nat.div_eq_of_lt (mem_range.mp hi),zero_add,one_mul]
      _ = _ := by simp
  rw [h]
  have g (i : ℕ) : ((r+i)/r+1)*r=(i/r+1)*r+r := by
    rw [add_comm r i,Nat.add_div_right _ hr,add_mul,one_mul]
  simp [g,sum_add_distrib]
  ring

theorem closed_form (m : ℕ) (hr : 0 < r) :
    2*count m r = m*(m+r)+(m%r)*(r-m%r) := by
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    by_cases hm : m<r
    · rw [short hm,Nat.mod_eq_of_lt hm]
      have t : m*(r-m) + m*m=m*r := by rw [← mul_add,Nat.sub_add_cancel hm.le]
      nlinarith
    · have h : m-r < m := by omega
      have e := ih _ h
      let a := m-r
      have ha : m=r+a := (Nat.add_sub_of_le (by omega : r ≤ m)).symm
      change 2*count a r=a*(a+r)+a%r*(r-a%r) at e
      rw [ha,add_strip a hr,Nat.add_mod_left]
      nlinarith

theorem match_budget (m : ℕ) (hr : 0 < r) :
    #((large m r) ∪ ((large m r).image (target r))) = 2 * #(large m r) ∧
    #(large m r) ≤ count m r := by
  have e := card_image_of_injOn (s := large m r) injective
  refine ⟨by rw [card_union_of_disjoint (disjoint hr),e,two_mul],?_⟩
  rw [← small_card m hr, ← e]
  exact card_le_card (image_subset_iff.mpr fun _ h => into hr h)

end ATGNotes.PairCount
