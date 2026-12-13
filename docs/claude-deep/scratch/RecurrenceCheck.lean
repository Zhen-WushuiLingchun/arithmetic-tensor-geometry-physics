/-
深度会话的草稿核查（不属于讲义的 Lean 库，不被 lake 构建）。

目的：
1. 检验上游两条陈述（`irrationality_exponent`、`integer_subspace`）连同它们的定义，
   能否在 Lean 4.36.0 + Mathlib v4.36.0 下原样写成 `Prop`，作为显式假设使用。
   陈述抄自 `openai-math/lean/ComparatorChallenges/CurvePeriodApproximation.lean` 第 16–39 行
   与 `CurvePeriodSubspace.lean` 第 16–32、84–94 行。
2. 证明 `integer_subspace` 在没有有限素位（S = ∅）时的特例，这是回归指数用到的形式。
3. 证明两个有限事实：五格点环的 `M = √2 U` 满足 `M Mᵀ = 2`；
   模 2 之后的格点和动力学（Rule 90）永不为零。
-/
import Mathlib

noncomputable section

namespace RecurrenceCheck

open KaehlerDifferential Filter

local notation "ℚ̄" => algebraicClosure ℚ ℂ

/-- 上游定义，原样抄录。 -/
def iteratedIntegral {A : Type} (c : ℝ → A → ℂ) : List (List (A × A)) → ℝ → ℂ
  | [], _ => 1
  | ω :: l, t => ∫ s in (0 : ℝ)..t,
      (ω.map fun p => c s p.1 * deriv (fun u => c u p.2) s).sum * iteratedIntegral c l s

/-- 上游定义，原样抄录。 -/
def curvePeriodField : IntermediateField ℚ̄ ℂ :=
  IntermediateField.adjoin ℚ̄ {z | ∃ (A : Type) (_ : CommRing A) (_ : Algebra ℚ̄ A)
    (_ : Algebra.Smooth ℚ̄ A) (c : ℝ → A →ₐ[ℚ̄] ℂ),
    Module.rankAtStalk (R := A) Ω[A⁄ℚ̄] = 1 ∧
    (∀ f, ContinuousOn (fun s => c s f) (Set.Icc 0 1)) ∧
    (∃ (n : ℕ) (t : ℕ → ℝ), t 0 = 0 ∧ t n = 1 ∧
      ∀ i, i < n → t i < t (i + 1) ∧
        ∀ f, ContDiffOn ℝ 1 (fun s => c s f) (Set.Icc (t i) (t (i + 1)))) ∧
    (∀ f, c 0 f ∈ ℚ̄) ∧ (∀ f, c 1 f ∈ ℚ̄) ∧
    ∃ l, z = iteratedIntegral (fun s => c s) l 1}

/-- 上游 `irrationality_exponent` 的陈述。 -/
def IrrationalityExponentStatement : Prop :=
  ∀ (ξ : ℝ), (ξ : ℂ) ∈ curvePeriodField → Irrational ξ →
    (⨆ w : ℝ, ⨆ (_ : ∃ᶠ n : ℕ in atTop, ∃ m : ℤ,
      ξ ≠ m / n ∧ |ξ - m / n| < n ^ (-w)), (w : EReal)) = 2

local instance primeFact (p : Nat.Primes) : Fact p.val.Prime := ⟨p.2⟩

/-- 上游 `integer_subspace` 的陈述。 -/
def IntegerSubspaceStatement : Prop :=
  ∀ (S : Finset Nat.Primes) (d : Type) [Fintype d],
    2 ≤ Fintype.card d → ∀ (A : Matrix d d ℂ) (B : ∀ p : S, Matrix d d (PadicAlgCl p.val.val)),
    LinearIndependent ℂ A.row →
    (∀ p, LinearIndependent (PadicAlgCl p.val.val) (B p).row) →
    (∀ i j, A i j ∈ curvePeriodField) →
    (∀ p i j, IsAlgebraic ℚ (B p i j)) → ∀ (ε : ℝ), 0 < ε →
    ∃ U : Finset (Submodule ℚ (d → ℚ)), (∀ W ∈ U, W ≠ ⊤) ∧
      ∀ x : d → ℤ, x ≠ 0 →
        (∏ i, ‖A.mulVec (fun j => x j) i‖) *
          (∏ p : S, ∏ i, ‖(B p).mulVec (fun j => x j) i‖) ≤ ‖x‖ ^ (-ε) →
        ∃ W ∈ U, (fun j => (x j : ℚ)) ∈ W

/-- 没有有限素位时的特例：系数取自曲线周期域的实子空间定理。 -/
theorem integer_subspace_archimedean (h : IntegerSubspaceStatement)
    (d : Type) [Fintype d] (hd : 2 ≤ Fintype.card d) (A : Matrix d d ℂ)
    (ha : LinearIndependent ℂ A.row) (hA : ∀ i j, A i j ∈ curvePeriodField)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ U : Finset (Submodule ℚ (d → ℚ)), (∀ W ∈ U, W ≠ ⊤) ∧
      ∀ x : d → ℤ, x ≠ 0 →
        (∏ i, ‖A.mulVec (fun j => (x j : ℂ)) i‖) ≤ ‖x‖ ^ (-ε) →
        ∃ W ∈ U, (fun j => (x j : ℚ)) ∈ W := by
  obtain ⟨U, hU, hcov⟩ := h ∅ d hd A (fun p => absurd p.2 (Finset.notMem_empty _)) ha
    (fun p => absurd p.2 (Finset.notMem_empty _)) hA
    (fun p => absurd p.2 (Finset.notMem_empty _)) ε hε
  refine ⟨U, hU, fun x hx hprod => hcov x hx ?_⟩
  simpa using hprod

end RecurrenceCheck

end

namespace RecurrenceCheck

/-- 五格点环上 `M = √2 U`：基矢 `2 j + c`，硬币 `c = 0` 右移、`c = 1` 左移。 -/
def M5 : Matrix (Fin 10) (Fin 10) ℤ := Matrix.of fun r c =>
  let j := c.val / 2; let ci := c.val % 2; let jo := r.val / 2; let co := r.val % 2
  if (co = 0 ∧ jo = (j + 1) % 5) ∨ (co = 1 ∧ jo = (j + 4) % 5) then
    (if co = 1 ∧ ci = 1 then -1 else 1) else 0

/-- 幺正性的整数形式。 -/
theorem M5_mul_transpose : M5 * M5.transpose = 2 • (1 : Matrix (Fin 10) (Fin 10) ℤ) := by
  decide +kernel

/-- 模 2 之后格点和的动力学：五格点环的邻接矩阵，即 Rule 90。 -/
def A5 : Matrix (Fin 5) (Fin 5) (ZMod 2) := Matrix.of fun i j =>
  if j = i + 1 ∨ i = j + 1 then 1 else 0

theorem A5_pow_four : A5 ^ 4 = A5 := by decide +kernel

theorem A5_ne_zero : A5 ≠ 0 := by decide +kernel

/-- Rule 90 在五格点环上不是幂零的。 -/
theorem A5_pow_ne_zero (t : ℕ) : A5 ^ t ≠ 0 := by
  intro h
  have key : ∀ k : ℕ, A5 ^ (1 + 3 * k) = A5 := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have e : 1 + 3 * (k + 1) = (1 + 3 * k) + 3 := by ring
      rw [e, pow_add, ih, ← pow_succ']
      exact A5_pow_four
  have h2 : A5 ^ (1 + 3 * t) = 0 := by
    have e : 1 + 3 * t = t + (1 + 2 * t) := by ring
    rw [e, pow_add, h, zero_mul]
  rw [key t] at h2
  exact A5_ne_zero h2

end RecurrenceCheck

#print axioms RecurrenceCheck.integer_subspace_archimedean
#print axioms RecurrenceCheck.M5_mul_transpose
#print axioms RecurrenceCheck.A5_pow_ne_zero
