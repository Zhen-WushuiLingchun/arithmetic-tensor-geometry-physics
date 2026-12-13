module

public import ATGNotes.Angular
public import ATGNotes.Moments
public import ATGNotes.ZetaBox
public import Mathlib.NumberTheory.LSeries.RiemannZeta
public import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
public import Mathlib.FieldTheory.AlgebraicClosure

/-! The hypothesis "OddInput" matches the mathematical statement of
openai/math 0a7d702, lean/ComparatorChallenges/HoffmanBasis.lean, lines
56-59. That file is a statement interface. No upstream proof is imported.
The real Dirichlet sums here are identified with Mathlib's analytic zeta
function before the conditional result is specialized. -/
@[expose] public noncomputable section
namespace ATGNotes.ZetaInterface

abbrev Alg := algebraicClosure ℚ ℂ
abbrev Base := IntermediateField.adjoin Alg ({(Real.pi : ℂ)} : Set ℂ)

def data : Option ℕ → ℂ
  | none => (Real.pi : ℂ)
  | some n => riemannZeta (2 * n + 3)

def OddInput : Prop := AlgebraicIndependent Alg data

def odd (n : ℕ) := riemannZeta (2*(n:ℂ)+3)

theorem series (n : ℕ) :
    odd n = (ZetaBox.value (2*n+2) : ℂ) := by
  have hs : 1 < ((↑(2*n+2+1) : ℂ).re) := by
    rw [Complex.natCast_re]
    exact_mod_cast (show 1 < 2*n+2+1 by omega)
  unfold odd ZetaBox.value
  rw [show 2*(n:ℂ)+3 = ↑(2*n+2+1) by push_cast; ring,
    zeta_eq_tsum_one_div_nat_add_one_cpow hs, Complex.ofReal_tsum]
  apply tsum_congr
  intro i
  rw [Complex.cpow_natCast]
  simp [ZetaBox.term]

theorem over_pi (h : OddInput) : AlgebraicIndependent Base odd := by
  let shift : ℕ ⊕ Unit → Option ℕ := Sum.elim some (fun _ => none)
  have hi : Function.Injective shift := by
    intro i j h
    cases i <;> cases j <;> simp_all [shift]
  have hh : AlgebraicIndependent Alg (Sum.elim odd (fun _ : Unit => (Real.pi:ℂ))) := by
    have hf : data ∘ shift = Sum.elim odd (fun _ : Unit => (Real.pi:ℂ)) := by
      funext i; cases i <;> rfl
    rw [← hf]
    exact AlgebraicIndependent.comp h shift hi
  have ht := (AlgebraicIndependent.sumElim_iff.mp hh).2
  rw [Set.range_const] at ht
  exact IntermediateField.algebraicIndependent_adjoin_iff.mpr ht

def readings (d : ℕ) (k : Fin d) : ℂ := ZetaBox.value (2*k.val+2)

theorem read_independent (h : OddInput) (d : ℕ) :
    AlgebraicIndependent Base (readings d) := by
  have eq : readings d = odd ∘ (Fin.val : Fin d → ℕ) := by
    funext k; exact (series k.val).symm
  rw [eq]
  exact (over_pi h).comp _ Fin.val_injective

theorem tower (h : OddInput) {n d : ℕ} (w : Fin n → ℂ) (a : Fin n → Base)
    (he : Moments.agrees (readings d) (algebraMap Base ℂ ∘ a) w) : d ≤ n :=
  Moments.fixed (read_independent h d).linearIndependent w a he

theorem mixed (h : OddInput) {n d r : ℕ} {x w : Fin n → ℂ} {t : Fin r → ℂ}
    (he : Moments.agrees (readings d) x w)
    (hp : ∀ i, (∃ a, x i = algebraMap Base ℂ a) ∨ x i ∈ Set.range t) :
    d ≤ n + min r n := Moments.mixed (read_independent h d) he hp

theorem angles (h : OddInput) {I : Type*} [Fintype I] [LinearOrder I]
    {w : ℕ} {a b : I → ℕ} (hw : ∀ i, 2*a i + 3*b i = w)
    (hb : ∀ i, 0 < b i) (hs : StrictMono b) :
    AlgebraicIndependent Base fun i => MvPolynomial.aeval odd (Angular.ep Base (a i) (b i)) :=
  Angular.fixed_weight (over_pi h) hw hb hs

abbrev Slot (w : ℕ) :=
  {b : Fin (w+1) // 0 < b.val ∧ 3*b.val ≤ w ∧ (w-3*b.val)%2 = 0}

def first {w : ℕ} (i : Slot w) := (w-3*i.val.val)/2

def entry (w : ℕ) (i : Slot w) : ℂ :=
  MvPolynomial.aeval odd (Angular.ep Base (first i) i.val.val)

theorem all_entries (h : OddInput) (w : ℕ) :
    AlgebraicIndependent Base (entry w) := by
  apply angles h (w:=w) (a:=first) (b:=fun i : Slot w => i.val.val)
  · intro i
    have hm := i.property
    unfold first
    omega
  · exact fun i => i.property.1
  · exact fun _ _ hij => hij

theorem rational_dimension (h : OddInput) (w : ℕ) :
    Module.finrank ℚ (Submodule.span ℚ (Set.range (entry w))) = Fintype.card (Slot w) :=
  finrank_span_eq_card ((all_entries h w).linearIndependent.restrict_scalars' ℚ)

end ATGNotes.ZetaInterface
