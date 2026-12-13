module

public import ATGNotes.BlockRank
import Mathlib.Tactic.Abel

/-! Chapter 8. The incidence code of an arbitrary finite graph. A quotient by
endpoint identifications counts components, including isolated vertices. -/
@[expose] public noncomputable section
namespace ATGNotes.EdgeCode

variable {V E F : Type} (A : Type) [AddCommGroup A]

def ends (u v : E → V) (x y : V) : Prop := ∃ e, u e = x ∧ v e = y

def pieces (u v : E → V) := Nat.card (Quot (ends u v))

def grad (u v : E → V) : (V → A) →+ (E → A) where
  toFun g e := g (u e) - g (v e)
  map_zero' := by ext; simp
  map_add' g h := by ext; simp; abel

theorem grad_apply (u v : E → V) (g : V → A) (e : E) :
    grad A u v g e = g (u e) - g (v e) := rfl

def kernelEquiv (u v : E → V) : (grad A u v).ker ≃ (Quot (ends u v) → A) where
  toFun g := Quot.lift g.val (by
    rintro _ _ ⟨e,rfl,rfl⟩
    have h : grad A u v g.val = 0 := g.property
    exact sub_eq_zero.mp (congrFun h e))
  invFun k := ⟨fun x => k (Quot.mk _ x), by
    change grad A u v _ = 0
    ext e
    have he : Quot.mk (ends u v) (u e) = Quot.mk _ (v e) := Quot.sound ⟨e,rfl,rfl⟩
    simp [grad_apply, he]⟩
  left_inv _ := rfl
  right_inv k := by
    ext x
    exact Quot.inductionOn x fun _ => rfl

def words (u v : E → V) : ℕ := Nat.card (grad A u v).range

theorem piece_bound [Finite V] (u v : E → V) : pieces u v ≤ Nat.card V :=
  Nat.card_le_card_of_surjective _ Quot.mk_surjective

theorem count [Finite V] [Finite A] (u v : E → V) :
    words A u v = Nat.card A ^ (Nat.card V - pieces u v) := by
  let : Finite (Quot (ends u v)) := Finite.of_surjective _ Quot.mk_surjective
  have hk : Nat.card (grad A u v).ker = Nat.card A ^ pieces u v :=
    (Nat.card_congr (kernelEquiv A u v)).trans Nat.card_fun
  have t := (grad A u v).ker.card_mul_index
  rw [AddSubgroup.index_ker, hk, Nat.card_fun] at t
  apply Nat.mul_right_cancel (show 0 < Nat.card A ^ pieces u v from pow_pos Nat.card_pos _)
  rw [Nat.pow_sub_mul_pow _ (piece_bound u v), Nat.mul_comm]
  exact t

def join (u : E → V) (x : F → V) : E ⊕ F → V := Sum.elim u x

variable (u v : E → V) (x y : F → V)

/-- Restrict a gradient word to the two edge sets, with no arbitrary choice
of a preferred potential. -/
def split : (grad A (join u x) (join v y)).range →
    (grad A u v).range × (grad A x y).range := fun w =>
  (⟨fun i => w.val (.inl i), by
    obtain ⟨g,hg⟩ := w.property
    exact ⟨g,funext fun i => congrFun hg (.inl i)⟩⟩,
   ⟨fun j => w.val (.inr j), by
    obtain ⟨g,hg⟩ := w.property
    exact ⟨g,funext fun j => congrFun hg (.inr j)⟩⟩)

theorem split_injective : Function.Injective (split A u v x y) := by
  intro w z h
  apply Subtype.ext
  funext a
  rcases a with i|j
  · exact congrArg (fun r => r.1.val i) h
  · exact congrArg (fun r => r.2.val j) h

/-- The cardinality ratio which is the cut rank of the group code. -/
theorem cut [Finite V] [Finite E] [Finite F] [Finite A]
    (ha : 1 < Nat.card A) (hc : pieces (join u x) (join v y) = 1) :
    pieces u v + pieces x y ≤ Nat.card V + 1 ∧
    (words A u v * words A x y) / words A (join u x) (join v y)
      = Nat.card A ^ (Nat.card V + 1 - (pieces u v + pieces x y)) := by
  have h₁ := piece_bound u v
  have h₂ := piece_bound x y
  have h₃ := piece_bound (join u x) (join v y)
  rw [hc] at h₃
  have hh := Nat.card_le_card_of_injective _ (split_injective A u v x y)
  rw [Nat.card_prod] at hh
  change words A (join u x) (join v y) ≤ words A u v * words A x y at hh
  rw [count, count, count, hc, ← pow_add, Nat.pow_le_pow_iff_right ha] at hh
  refine ⟨by omega, ?_⟩
  rw [count, count, count, hc]
  apply Nat.div_eq_of_eq_mul_left (pow_pos (by omega) _)
  rw [← pow_add, ← pow_add]
  congr 1
  omega

theorem shared_boundary (n b a c : ℕ) (hub : b+a+c = n) (positive : 1 ≤ b) :
    n+1 - ((1+a)+(1+c)) = b-1 := by omega

end ATGNotes.EdgeCode
