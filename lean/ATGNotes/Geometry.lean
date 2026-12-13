module

public import ATGNotes.ThreeSites
public import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

@[expose] public noncomputable section
namespace ATGNotes.Geometry

/-- The sphere argument after the no-carry step, in arbitrary finite dimension. -/
theorem behrend {I : Type} [Fintype I] (a b c : I → ℤ)
    (h : ∀ i, a i + c i = 2 * b i)
    (h₁ : ∑ i, a i ^ 2 = ∑ i, b i ^ 2)
    (h₂ : ∑ i, c i ^ 2 = ∑ i, b i ^ 2) :
    a = b ∧ b = c := by
  have hsum : ∑ i, (a i - c i) ^ 2 = 0 := by
    calc
      _ = ∑ i, (2 * a i ^ 2 + 2 * c i ^ 2 - 4 * b i ^ 2) := by
        apply Finset.sum_congr rfl
        intro i _
        nlinarith [congrArg (fun t : ℤ => t ^ 2) (h i)]
      _ = 0 := by
        rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
          ← Finset.mul_sum, ← Finset.mul_sum, h₁, h₂]
        ring
  have point : ∀ i, (a i - c i) ^ 2 = 0 := by
    intro i
    exact (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg (a i - c i))).mp
      hsum i (Finset.mem_univ i)
  have eq (i : I) : a i = c i := by
    nlinarith [point i]
  constructor <;> funext i <;> linarith [h i, eq i]

/-- The eight sums of endpoints, before taking convex hulls. -/
def edgeSums {V : Type} [AddCommGroup V] (u v w : V) : Set V :=
  {0, u, v, w, u + v, v + w, w + u, u + v + w}

theorem triangle_difference {V : Type} [AddCommGroup V] (a b c : V) :
    edgeSums (b-a) (c-b) (a-c) = {0, b-a, c-b, a-c, c-a, a-b, b-c} := by
  unfold edgeSums
  rw [show (b-a) + (c-b) + (a-c) = 0 by abel,
      show (b-a) + (c-b) = c-a by abel,
      show (c-b) + (a-c) = a-b by abel,
      show (a-c) + (b-a) = b-c by abel]
  ext x
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
  tauto

/-- A two-label linear code and all three cuts, with amplitudes in ℂ. -/
def parity (a b c : Bool) : ℂ := if a ^^ b = c then 1 else 0

theorem parity_cuts :
    (Matrix.of (fun a (p : Bool × Bool) => parity a p.1 p.2)).rank = 2 ∧
    (Matrix.of (fun b (p : Bool × Bool) => parity p.1 b p.2)).rank = 2 ∧
    (Matrix.of (fun c (p : Bool × Bool) => parity p.1 p.2 c)).rank = 2 := by
  have h (a b c : Bool) :
      parity a b c = ThreeSites.evenCut a (b,c) ∧
      parity b a c = ThreeSites.evenCut a (b,c) ∧
      parity b c a = ThreeSites.evenCut a (b,c) := by
    cases a <;> cases b <;> cases c <;> simp [parity, ThreeSites.evenCut]
  rw [show (Matrix.of (fun a (p : Bool × Bool) => parity a p.1 p.2)) =
      ThreeSites.evenCut by ext a p; exact (h a p.1 p.2).1,
    show (Matrix.of (fun b (p : Bool × Bool) => parity p.1 b p.2)) =
      ThreeSites.evenCut by ext b p; exact (h b p.1 p.2).2.1,
    show (Matrix.of (fun c (p : Bool × Bool) => parity p.1 p.2 c)) =
      ThreeSites.evenCut by ext c p; exact (h c p.1 p.2).2.2]
  simp [ThreeSites.even_rank]

/-- Cost of the relay at separation s. -/
def cost (ρ s : ℝ) := 2 * Real.sqrt (1 + (1-s)^2) + ρ * s

/-- The analytic minimization in Chapter 2 including both endpoints.
No existence or exact-construction theorem about Euclidean spectra is assumed. -/
theorem cost_min (ρ : ℝ) (hρ : 0 ≤ ρ) (hr : ρ ^ 2 ≤ 2) :
    ∃ s : ℝ, s ∈ Set.Icc (0:ℝ) 1 ∧
      cost ρ s = ρ + Real.sqrt (4 - ρ ^ 2) ∧
      ∀ t : ℝ, t ∈ Set.Icc (0:ℝ) 1 → ρ + Real.sqrt (4 - ρ ^ 2) ≤ cost ρ t := by
  let a := Real.sqrt (4 - ρ ^ 2)
  have ha : 0 < a := Real.sqrt_pos.2 (by linarith)
  have ha2 : a^2 = 4 - ρ ^ 2 := Real.sq_sqrt (by linarith)
  have hle : ρ ≤ a := by nlinarith
  have identity (w : ℝ) :
      (2 * Real.sqrt (1+w^2))^2 - (a+ρ*w)^2 = (ρ-a*w)^2 := by
    have he := Real.sq_sqrt (show 0 ≤ 1+w^2 by positivity)
    linear_combination 4 * he - (1+w^2) * ha2
  have he : ρ - a*(ρ/a) = 0 := sub_eq_zero.2 (by rw [mul_div_cancel₀ _ ha.ne'])
  have hw : 0 ≤ ρ/a := by positivity
  refine ⟨1-ρ/a, ⟨sub_nonneg.2 ((div_le_one ha).2 hle), by linarith⟩, ?_, ?_⟩
  · have h := identity (ρ/a)
    rw [he] at h
    have eq : 2 * Real.sqrt (1+(ρ/a)^2) = a+ρ*(ρ/a) := by
      nlinarith [Real.sqrt_nonneg (1+(ρ/a)^2), mul_nonneg hρ hw]
    change cost ρ (1-ρ/a) = ρ+a
    rw [cost, sub_sub_cancel, eq]
    ring
  · intro t ht
    have hx := identity (1-t)
    have hu : 0 ≤ ρ * (1-t) := mul_nonneg hρ (sub_nonneg.2 ht.2)
    change ρ + a ≤ cost ρ t
    rw [cost]
    nlinarith [Real.sqrt_nonneg (1+(1-t)^2), sq_nonneg (ρ-a*(1-t))]

end ATGNotes.Geometry
