module

public import Mathlib.NumberTheory.Padics.PadicNorm
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Explicit local readings, lifting a square root of −1, the Pell recurrence,
and counting the new bits in a shear. These do not assume the adelic theory. -/
@[expose] public noncomputable section
namespace ATGNotes.LocalPlaces

theorem table :
    padicNorm 2 (45/28) = 4 ∧ padicNorm 3 (45/28) = 1/9 ∧
    padicNorm 5 (45/28) = 1/5 ∧ padicNorm 7 (45/28) = 7 ∧
    (45:ℚ)/28 * 4 * (1/9) * (1/5) * 7 = 1 := by
  have h (p : ℕ) [Fact p.Prime] :
      padicNorm p (45/28) =
        padicNorm p (3:ℕ) * padicNorm p (3:ℕ) * padicNorm p (5:ℕ) /
        (padicNorm p (2:ℕ) * padicNorm p (2:ℕ) * padicNorm p (7:ℕ)) := by
    rw [← padicNorm.mul, ← padicNorm.mul, ← padicNorm.mul, ← padicNorm.mul, ← padicNorm.div]
    norm_num
  have : Fact (Nat.Prime 2) := ⟨by decide⟩
  have : Fact (Nat.Prime 3) := ⟨by decide⟩
  have : Fact (Nat.Prime 5) := ⟨by decide⟩
  have : Fact (Nat.Prime 7) := ⟨by decide⟩
  rw [h 2, h 3, h 5, h 7]
  simp only [padicNorm.padicNorm_p_of_prime,
    padicNorm.padicNorm_of_prime_of_ne (by decide : 2 ≠ (3:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 2 ≠ (5:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 2 ≠ (7:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 3 ≠ (2:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 3 ≠ (5:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 3 ≠ (7:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 5 ≠ (2:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 5 ≠ (3:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 5 ≠ (7:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 7 ≠ (2:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 7 ≠ (3:ℕ)),
    padicNorm.padicNorm_of_prime_of_ne (by decide : 7 ≠ (5:ℕ))]
  norm_num

theorem other_places {p : ℕ} [Fact p.Prime] (ha : ¬p ∣ 45) (hb : ¬p ∣ 28) :
    padicNorm p (45/28) = 1 := by
  have h : padicNorm p ((45:ℕ) / ((28:ℕ):ℚ)) = 1 := by
    rw [padicNorm.div, (padicNorm.nat_eq_one_iff _).mpr ha,
      (padicNorm.nat_eq_one_iff _).mpr hb, one_div, inv_one]
  simpa using h

def pell : ℕ → ℤ × ℤ
  | 0 => (1,0)
  | n+1 => ((pell n).1 + 2 * (pell n).2, (pell n).1 + (pell n).2)

theorem pell_norm (n : ℕ) :
    (pell n).1^2 - 2*(pell n).2^2 = (-1)^n := by
  induction n with
  | zero => norm_num [pell]
  | succ n ih =>
    rw [pell, pow_succ (-1), ← ih]
    dsimp
    ring

/-- The dropped term is divisible by the next power, for every j ≥ 1. -/
theorem lift (p u t : ℤ) (j : ℕ) :
    p^(j+2) ∣ ((u+t*p^(j+1))^2+1) - (u^2+1+2*u*t*p^(j+1)) := by
  refine ⟨t^2*p^j, ?_⟩
  ring

theorem lift_digits :
    (∀ t : Fin 5, ((2+5*t.val)^2+1)%25 = 0 ↔ t.val = 1) ∧
    (∀ t : Fin 5, ((7+25*t.val)^2+1)%125 = 0 ↔ t.val = 2) ∧
    (∀ u : Fin 3, (u.val^2+1)%3 ≠ 0) := by decide

theorem norm34 : (3:ℚ)^2+4^2=5^2 ∧ (3/5:ℚ)^2+(4/5:ℚ)^2 = 1 := by norm_num

/-- The fibre over u+a*j consists of all inputs whose second coordinate is j mod b. -/
theorem shear_fibre (u a b v j : ℕ) (ha : 0 < a) (hj : j < b) :
    (u+a*v) % (a*b) = (u+a*j) % (a*b) ↔ v % b = j := by
  change u+a*v ≡ u+a*j [MOD a*b] ↔ _
  rw [show (u+a*v ≡ u+a*j [MOD a*b]) ↔ a*v ≡ a*j [MOD a*b] from
    ⟨Nat.ModEq.add_left_cancel (Nat.ModEq.refl u), Nat.ModEq.add_left u⟩]
  change a*v % (a*b) = a*j % (a*b) ↔ _
  rw [Nat.mul_mod_mul_left, Nat.mul_mod_mul_left, Nat.mod_eq_of_lt hj]
  exact ⟨Nat.mul_left_cancel ha, congrArg (a*·)⟩

/-- An explicit bijection, not just a statement of equal probabilities.
Take a=2^j and b=2^(m-j). -/
def fibreEquiv (u a b j : ℕ) (ha : 0 < a) (hj : j < b) :
    Fin a ≃ {v : Fin (a*b) // (u+a*v.val) % (a*b) = (u+a*j) % (a*b)} where
  toFun k := ⟨⟨j+k.val*b, by
    have h := Nat.mul_le_mul_right b k.isLt
    rw [Nat.succ_mul] at h
    omega⟩, (shear_fibre u a b _ _ ha hj).mpr (by
      simp only [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hj])⟩
  invFun v := ⟨v.val.val / b, (Nat.div_lt_iff_lt_mul (by omega : 0 < b)).mpr v.val.isLt⟩
  left_inv k := by
    apply Fin.ext
    dsimp
    rw [Nat.add_mul_div_right _ _ (by omega : 0 < b), Nat.div_eq_of_lt hj, zero_add]
  right_inv v := by
    apply Subtype.ext
    apply Fin.ext
    dsimp
    have he := (shear_fibre u a b _ _ ha hj).mp v.property
    have hd := Nat.mod_add_div v.val.val b
    rw [he, Nat.mul_comm b] at hd
    exact hd

theorem fibre_size (u a b j : ℕ) (ha : 0 < a) (hj : j < b) :
    Fintype.card {v : Fin (a*b) // (u+a*v.val)%(a*b) = (u+a*j)%(a*b)} = a :=
  (Fintype.card_congr (fibreEquiv u a b j ha hj)).symm.trans (Fintype.card_fin a)

end ATGNotes.LocalPlaces
