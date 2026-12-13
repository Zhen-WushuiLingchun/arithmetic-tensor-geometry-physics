module

public import ATGNotes.ZetaInterface
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Chapter 16. Linear comparison for the three-loop diagram sum.
The actual integrals and the normalization of the physical total are
external inputs, not consequences of the odd-zeta hypothesis. -/
@[expose] public noncomputable section
namespace ATGNotes.Instanton
open ZetaInterface MvPolynomial

def combine (a b c d : ℚ) : ℂ :=
  (a:ℂ)+b*(Real.pi:ℂ)^2+c*odd 0+d*(Real.pi:ℂ)^4

theorem unique (h : OddInput) {a b c d : ℚ} (hz : combine a b c d = 0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  let p : MvPolynomial (Option ℕ) Alg :=
    C (a:Alg)+C (b:Alg)*X none^2+C (c:Alg)*X (some 0)+C (d:Alg)*X none^4
  have hp : p = 0 := by
    apply AlgebraicIndependent.eq_zero_of_aeval_eq_zero h
    simpa [p,data,combine,odd] using hz
  have val (x y : ℚ) : a+b*x^2+c*y+d*x^4=0 := by
    let e : Option ℕ → Alg := fun i => i.elim (x:Alg) (fun _ => y)
    have g := congrArg (eval e) hp
    simp [p,e] at g
    exact_mod_cast g
  have h₀ := val 0 0
  have h₁ := val 1 0
  have h₂ := val 2 0
  have h₃ := val 0 1
  norm_num at h₀ h₁ h₂ h₃
  exact ⟨h₀,by linarith,by linarith,by linarith⟩

def known (x y : ℂ) : ℂ :=
  (-189199/756000+(178*(x^2/6)-204*y+27*(x^4/90))/900) +
  (-73931/47250+289/900*(x^2/6)) +
  184/315-379/630-244/945+16/45+341/1152

theorem group (x y : ℂ) :
    known x y = -124333/86400+467/5400*x^2-17/75*y+x^4/3000 := by
  rw [known]
  ring

theorem remaining (h : OddInput) {a b c d : ℚ}
    (ht : known Real.pi (odd 0) + combine a b c d = -59/128) :
    a=21127/21600 ∧ b= -467/5400 ∧ c=17/75 ∧ d= -1/3000 := by
  have z : combine (a-21127/21600) (b+467/5400) (c-17/75) (d+1/3000)=0 := by
    rw [group,combine] at ht
    unfold combine
    push_cast
    linear_combination ht
  obtain ⟨ha,hb,hc,hd⟩ := unique h z
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

end ATGNotes.Instanton
