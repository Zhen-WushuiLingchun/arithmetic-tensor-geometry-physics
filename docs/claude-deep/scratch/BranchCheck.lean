/-
深度会话的草稿核查（不属于讲义的 Lean 库，不被 lake 构建）。

目的：
1. 检验上游 `HoffmanBasis.lean` 的三条陈述连同定义，能否在 Lean 4.36.0 + Mathlib v4.36.0 下
   写成 `Prop`，作为显式假设使用。定义抄自
   `openai-math/lean/ComparatorChallenges/HoffmanBasis.lean` 第 9–46 行。
2. 由"π 与奇 zeta 值代数无关"这一假设推出两条"系数分离"的结论。
3. 证明一个有限事实：3×3 顶点方格图的圈空间（环面码的圈气态）跨一条竖直割的割秩是 2²，
   即界面顶点数 3 减去 1。
-/
import Mathlib

noncomputable section

namespace BranchCheck

open MvPolynomial

local notation "ℚ̄" => algebraicClosure ℚ ℂ

/-- 上游定义，原样抄录。 -/
def Admissible (s : List ℕ) : Prop :=
  (∀ k ∈ s, 0 < k) ∧ ∀ k, s.getLast? = some k → 2 ≤ k

def mzvTerm (s : List ℕ) (m : {m : Fin s.length → ℕ // StrictMono m}) : ℝ :=
  ∏ i : Fin s.length, 1 / ((m.val i : ℝ) + 1) ^ (s.get i)

def mzv (s : List ℕ) : ℝ := ∑' m, mzvTerm s m

def digit (b : Bool) : ℕ := if b then 2 else 3

def digits (w : List Bool) : List ℕ := w.map digit

def weight (w : List Bool) : ℕ := (digits w).sum

def hoffman (w : List Bool) : ℂ := mzv (digits w)

section
variable (E : Type*) [Field E] [Algebra E ℂ]

def mzvSpace (n : ℕ) : Submodule E ℂ :=
  Submodule.span E {z | ∃ s, Admissible s ∧ s.sum = n ∧ (mzv s : ℂ) = z}

def mzvAlgebra : Subalgebra E ℂ :=
  Algebra.adjoin E {z | ∃ s, Admissible s ∧ (mzv s : ℂ) = z}

/-- 上游 `HoffmanBasisOver`。 -/
def HoffmanBasisOver : Prop :=
  LinearIndependent E hoffman ∧
  (mzvAlgebra E).toSubmodule = Submodule.span E (Set.range hoffman) ∧
  ∀ n,
    mzvSpace E n = Submodule.span E (hoffman '' {w | weight w = n}) ∧
    (Module.finrank E (mzvSpace E n) : ℚ) =
      PowerSeries.coeff n
        ((1 - PowerSeries.X ^ 2 - PowerSeries.X ^ 3 : PowerSeries ℚ)⁻¹)
end

/-- π, ζ(3), ζ(5), …。上游用匿名的模式匹配函数，这里起了名字。 -/
def zetaFamily : Option ℕ → ℂ
  | none => (Real.pi : ℂ)
  | some n => riemannZeta (2 * n + 3)

/-- 上游 `algebraicIndependent_pi_oddZeta` 的陈述。 -/
def OddZetaIndependence : Prop := AlgebraicIndependent ℚ̄ zetaFamily

/-- 上游 `hoffman_basis_rat` 与 `hoffman_basis_alg` 的陈述。 -/
def HoffmanBasisStatement : Prop := HoffmanBasisOver ℚ ∧ HoffmanBasisOver ℚ̄

/-- 系数分离：两个代数系数的多项式在 (π, ζ(3), ζ(5), …) 处取值相同，则它们是同一个多项式。 -/
theorem coeff_separation (h : OddZetaIndependence) (p q : MvPolynomial (Option ℕ) ℚ̄)
    (hpq : aeval zetaFamily p = aeval zetaFamily q) : p = q := h hpq

/-- ζ(3) 不是 π³ 的代数倍数。 -/
theorem zeta3_ne_alg_mul_pi_cubed (h : OddZetaIndependence) (c : ℚ̄) :
    riemannZeta 3 ≠ (c : ℂ) * (Real.pi : ℂ) ^ 3 := by
  intro heq
  have hz : zetaFamily (some 0) = riemannZeta 3 := by simp [zetaFamily]
  have hpi : zetaFamily none = (Real.pi : ℂ) := rfl
  have hp : aeval zetaFamily
      (X (some 0) - C c * X none ^ 3 : MvPolynomial (Option ℕ) ℚ̄) = 0 := by
    rw [map_sub, map_mul, map_pow, aeval_X, aeval_X, aeval_C, hz, hpi, heq]
    exact sub_self _
  have h0 : (X (some 0) - C c * X none ^ 3 : MvPolynomial (Option ℕ) ℚ̄) = 0 :=
    h (by rw [hp, map_zero])
  have h1 := congrArg
    (fun p : MvPolynomial (Option ℕ) ℚ̄ => p.coeff (Finsupp.single (some 0) 1)) h0
  simp [MvPolynomial.coeff_sub, MvPolynomial.coeff_C_mul, MvPolynomial.coeff_X_pow,
    MvPolynomial.coeff_X, Finsupp.single_eq_single_iff] at h1

end BranchCheck

end

namespace ToricCheck

/-- 3×3 顶点方格图：12 条边编号 0–11，每个顶点给出与它相连的边的位掩码。 -/
def vertexMasks : List Nat := [65, 131, 258, 580, 1164, 2312, 528, 1072, 2080]

/-- 12 位掩码中 1 的个数的奇偶。 -/
def parity (x : Nat) : Bool := (List.range 12).foldl (fun acc i => acc != x.testBit i) false

/-- 每个顶点处都有偶数条边：闭合圈构型。 -/
def isCycle (c : Nat) : Bool := vertexMasks.all fun m => !parity (c &&& m)

/-- 圈空间 `Z₁(G; 𝔽₂)`，即环面码圈气态的支集。 -/
def code : Finset Nat := (Finset.range 4096).filter fun c => isCycle c = true

/-- 投影到一部分边上。 -/
def proj (mask : Nat) : Finset Nat := code.image fun c => c &&& mask

theorem code_card : code.card = 2 ^ 4 := by decide +kernel

/-- 竖直割：左边 5 条边（掩码 597），右边 7 条边（掩码 3498），界面上有 3 个顶点。
割秩 `|π_A C| |π_B C| / |C| = 2²`。 -/
theorem cut_rank : (proj 597).card * (proj 3498).card = 2 ^ 2 * code.card := by
  decide +kernel

end ToricCheck

#print axioms BranchCheck.coeff_separation
#print axioms BranchCheck.zeta3_ne_alg_mul_pi_cubed
#print axioms ToricCheck.cut_rank
