module

public import ATGNotes.Parameters
public import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! A change of entries need not be polynomial. If n readings generate a
field containing n independent elements, they too are independent.
Applications here require the stated period or determinant hypotheses. -/
@[expose] public noncomputable section
namespace ATGNotes.PeriodTable
open Set AlgebraicIndependent IntermediateField

variable {K L : Type*} [Field K] [Field L] [Algebra K L]

theorem independent {I J : Type*} [Fintype I] [Fintype J] {a : I → L} {b : J → L}
    (ha : AlgebraicIndependent K a) (he : Fintype.card I = Fintype.card J)
    (h : ∀ i, a i ∈ adjoin K (range b)) : AlgebraicIndependent K b := by
  apply Parameters.equality_case ha _ he
  intro i
  rw [matroid_closure_eq, SetLike.mem_coe, Subalgebra.mem_algebraicClosure,
    ← IntermediateField.isAlgebraic_adjoin_iff]
  exact isAlgebraic_algebraMap (⟨a i,h i⟩ : adjoin K (range b))

theorem component {J : Type*} (b : J → L) (j : J) :
    b j ∈ adjoin K (range b) := subset_adjoin _ _ (mem_range_self _)

theorem four {x₁ x₂ x₃ x₄ y₁ y₂ y₃ y₄ : L}
    (h : AlgebraicIndependent K ![x₁,x₂,x₃,x₄])
    (recovers : ∀ W : IntermediateField K L,
      y₁ ∈ W → y₂ ∈ W → y₃ ∈ W → y₄ ∈ W →
      x₁ ∈ W ∧ x₂ ∈ W ∧ x₃ ∈ W ∧ x₄ ∈ W) :
    AlgebraicIndependent K ![y₁,y₂,y₃,y₄] := by
  let y := ![y₁,y₂,y₃,y₄]
  obtain ⟨e,f,g,k⟩ := recovers (adjoin K (range y)) (component y 0)
    (component y 1) (component y 2) (component y 3)
  apply independent h rfl
  intro i
  fin_cases i
  · exact e
  · exact f
  · exact g
  · exact k

theorem after_fixing {p x y z : L} (h : AlgebraicIndependent K ![x,y,z,p]) :
    AlgebraicIndependent (adjoin K ({p} : Set L)) ![x,y,z] := by
  let i : Fin 3 ⊕ Unit → Fin 4 := Sum.elim Fin.castSucc fun _ => 3
  have inj : Function.Injective i := by
    intro a b
    rcases a with a|⟨⟩ <;> rcases b with b|⟨⟩
    · simp [i]
    · fin_cases a <;> simp [i]
    · fin_cases b <;> simp [i]
    · simp
  have he : ![x,y,z,p] ∘ i = Sum.elim ![x,y,z] (fun _ : Unit => p) := by
    funext j
    rcases j with j|⟨⟩
    · fin_cases j <;> rfl
    · rfl
  have g := h.comp i inj
  rw [he] at g
  have v := (AlgebraicIndependent.sumElim_iff.mp g).2
  rw [range_const] at v
  exact IntermediateField.algebraicIndependent_adjoin_iff.mpr v

/-- Recover both entries of a column with two independent rows. -/
theorem pair (W : IntermediateField K L) {a b c d x y : L}
    (ha : a ∈ W) (hb : b ∈ W) (hc : c ∈ W) (hd : d ∈ W)
    (hne : a*d-b*c ≠ 0) (h : a*x+b*y ∈ W) (g : c*x+d*y ∈ W) :
    x ∈ W ∧ y ∈ W := by
  have det := sub_mem (mul_mem ha hd) (mul_mem hb hc)
  have e : (d*(a*x+b*y)-b*(c*x+d*y))/(a*d-b*c)=x := by
    rw [div_eq_iff hne]
    ring
  have f : (a*(c*x+d*y)-c*(a*x+b*y))/(a*d-b*c)=y := by
    rw [div_eq_iff hne]
    ring
  exact ⟨e ▸ W.div_mem (sub_mem (mul_mem hd h) (mul_mem hb g)) det,
    f ▸ W.div_mem (sub_mem (mul_mem ha g) (mul_mem hc h)) det⟩

/-- The two columns may be sampled at different pairs of orders. -/
theorem sample {x y v w : L} {a b c d e f g k : K}
    (h : AlgebraicIndependent K ![x,y,v,w]) (p : a*d-b*c ≠ 0) (q : e*k-f*g ≠ 0) :
    let r := algebraMap K L
    AlgebraicIndependent K ![r a*x+r b*y,r c*x+r d*y,r e*v+r f*w,r g*v+r k*w] := by
  dsimp only
  apply four h
  intro W h₁ h₂ h₃ h₄
  have h5 : algebraMap K L a * algebraMap K L d - algebraMap K L b * algebraMap K L c ≠ 0 := by
    rw [← map_mul, ← map_mul, ← map_sub]
    exact (map_ne_zero _).mpr p
  have h6 : algebraMap K L e * algebraMap K L k - algebraMap K L f * algebraMap K L g ≠ 0 := by
    rw [← map_mul, ← map_mul, ← map_sub]
    exact (map_ne_zero _).mpr q
  obtain ⟨u₁,u₂⟩ := pair W (W.algebraMap_mem _) (W.algebraMap_mem _)
    (W.algebraMap_mem _) (W.algebraMap_mem _) h5 h₁ h₂
  exact ⟨u₁,u₂,pair W (W.algebraMap_mem _) (W.algebraMap_mem _)
    (W.algebraMap_mem _) (W.algebraMap_mem _) h6 h₃ h₄⟩

/-- The lattice readings depend rationally on the full period table;
the Legendre relation is part of the input together with nonvanishing. -/
theorem impurity [CharZero L] {k e k' e' A B p z : L} {m s : K}
    (h : AlgebraicIndependent K ![k,e,k',e'])
    (leg : k*e'+e*k'-k*k'=p/2) (hk : k' ≠ 0) (hs : s≠0)
    (hd : A^2+B^2 ≠ 0) (ha : k=2*p*algebraMap K L s*A)
    (hb : k'=2*p*algebraMap K L s*B)
    (hz : z=4*algebraMap K L s*(e'-algebraMap K L m*k')) :
    AlgebraicIndependent (adjoin K ({p} : Set L)) ![A/(A^2+B^2),B/(A^2+B^2),z] := by
  apply after_fixing
  apply four h
  intro W hx hy hZ hp
  have ht : (2:L) ∈ W := by simp
  have hf : (4:L) ∈ W := by simp
  have hD : (A/(A^2+B^2))^2+(B/(A^2+B^2))^2=1/(A^2+B^2) := by
    field_simp
  have hR := add_mem (pow_mem hx 2) (pow_mem hy 2)
  rw [hD] at hR
  have hA : A ∈ W := by
    have t := W.div_mem hx hR
    rwa [div_div_div_cancel_right₀ hd,div_one] at t
  have hB : B ∈ W := by
    have t := W.div_mem hy hR
    rwa [div_div_div_cancel_right₀ hd,div_one] at t
  have hfac := mul_mem (mul_mem ht hp) (W.algebraMap_mem s)
  have hK : k ∈ W := ha.symm ▸ mul_mem hfac hA
  have hK' : k' ∈ W := hb.symm ▸ mul_mem hfac hB
  have hE' : e' ∈ W := by
    have hs' := (map_ne_zero (algebraMap K L)).mpr hs
    have h4 : (4:L) * algebraMap K L s ≠ 0 := mul_ne_zero (by norm_num) hs'
    have t := W.div_mem hZ (mul_mem hf (W.algebraMap_mem s))
    rw [hz,mul_div_cancel_left₀ _ h4] at t
    simpa only [sub_add_cancel] using add_mem t (mul_mem (W.algebraMap_mem m) hK')
  have hE : e ∈ W := by
    have id : (p/2+k*k'-k*e')/k'=e := by
      rw [div_eq_iff hk,← leg]
      ring
    rw [← id]
    exact W.div_mem (sub_mem (add_mem (W.div_mem hp ht) (mul_mem hK hK')) (mul_mem hK hE')) hK'
  exact ⟨hK,hE,hK',hE'⟩

/-- Legendre's equation recovers the scale after dividing every entry by p. -/
theorem normalized [CharZero L] {k e k' e' p : L}
    (h : AlgebraicIndependent K ![k,e,k',e'])
    (leg : k*e'+e*k'-k*k'=p/2) (hp : p ≠ 0) :
    AlgebraicIndependent K ![k/p,e/p,k'/p,e'/p] := by
  apply four h
  intro W a b c d
  have hh : 2*(k/p*(e'/p)+e/p*(k'/p)-k/p*(k'/p))=1/p := by
    calc
      _ = 2*(k*e'+e*k'-k*k')/p^2 := by ring
      _ = _ := by rw [leg]; field_simp
  have ht : (2:L) ∈ W := by simp
  have hp' : 1/p ∈ W := hh ▸
    mul_mem ht (sub_mem (add_mem (mul_mem a d) (mul_mem b c)) (mul_mem a c))
  have hm : p ∈ W := by simpa using W.inv_mem hp'
  exact ⟨by simpa [hp] using mul_mem a hm,by simpa [hp] using mul_mem b hm,
    by simpa [hp] using mul_mem c hm,by simpa [hp] using mul_mem d hm⟩

/-- With k,e denoting K/π,E/π, a value x and the slope y of Φ₃ at
one energy recover both entries. The identities are (10.7)–(10.8)
up to the choice of parameter. Only the inverse expressions are used. -/
theorem phase_pair (W : IntermediateField K L) {k e x y : L} {m D v l : K}
    (a : x ∈ W) (b : y ∈ W)
    (hx : k = algebraMap K L D * x)
    (hy : e = (1-algebraMap K L m) *
      (algebraMap K L m * (2*algebraMap K L D/algebraMap K L v *
        (y + algebraMap K L l*x)) + k)) :
    k ∈ W ∧ e ∈ W := by
  have h : k ∈ W := hx.symm ▸ mul_mem (W.algebraMap_mem D) a
  have ht : (2:L) ∈ W := by simp
  have dy := mul_mem (W.div_mem (mul_mem ht (W.algebraMap_mem D)) (W.algebraMap_mem v))
    (add_mem b (mul_mem (W.algebraMap_mem l) a))
  rw [hy]
  exact ⟨h,mul_mem (sub_mem (one_mem _) (W.algebraMap_mem m))
    (add_mem (mul_mem (W.algebraMap_mem m) dy) h)⟩

theorem two_energies [CharZero L] {k e k' e' p x y x' y' : L}
    {m D v l m' D' v' l' : K}
    (h : AlgebraicIndependent K ![k,e,k',e'])
    (leg : k*e'+e*k'-k*k'=p/2) (hp : p ≠ 0)
    (hx : k/p = algebraMap K L D * x)
    (hy : e/p = (1-algebraMap K L m) *
      (algebraMap K L m * (2*algebraMap K L D/algebraMap K L v *
        (y + algebraMap K L l*x)) + k/p))
    (hx' : k'/p = algebraMap K L D' * x')
    (hy' : e'/p = (1-algebraMap K L m') *
      (algebraMap K L m' * (2*algebraMap K L D'/algebraMap K L v' *
        (y' + algebraMap K L l'*x')) + k'/p)) :
    AlgebraicIndependent K ![x,y,x',y'] := by
  apply four (normalized h leg hp)
  intro W a b c d
  obtain ⟨s,t⟩ := phase_pair W a b hx hy
  exact ⟨s,t,phase_pair W c d hx' hy'⟩

end ATGNotes.PeriodTable
