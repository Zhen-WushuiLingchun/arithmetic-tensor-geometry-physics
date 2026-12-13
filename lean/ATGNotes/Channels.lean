module

public import ATGNotes.ZetaInterface
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith

/-! Four point scalar amplitudes. The special-function expansions are derived
in the text. The last theorem takes the upstream independence statement as
an explicit hypothesis. -/
@[expose] public noncomputable section
namespace ATGNotes.Channels

variable {K : Type*} [Field K] [CharZero K]

def U (z : K) := (3+z)/4
def V (z : K) := (1-z)/4

theorem symmetric (s c : K) :
    let t := -s/2 * (1-c)
    let u := -s/2 * (1+c)
    s+t+u = 0 ∧ (s^2+t^2+u^2)/2 = s^2*U (c^2) ∧ s*t*u = s^3*V (c^2) := by
  dsimp [U,V]
  exact ⟨by ring,by ring,by ring⟩

theorem cubic (s t u v : K) (h : s+t+u=0) :
    (v-s)*(v-t)*(v-u)=v^3-(s^2+t^2+u^2)/2*v-s*t*u := by
  rw [show u= -(s+t) by linear_combination h]
  ring

def power (s t u : K) (n : ℕ) := s^n+t^n+u^n

theorem recurrence (s t u : K) (h : s+t+u=0) (n : ℕ) :
    power s t u (n+3) = (s^2+t^2+u^2)/2*power s t u (n+1) +
      s*t*u*power s t u n := by
  unfold power
  simp only [pow_add]
  linear_combination -s^n * cubic s t u s h - t^n * cubic s t u t h - u^n * cubic s t u u h

omit [CharZero K] in
theorem collision (s t u : K) (h : s+t+u=0) :
    25*power s t u 3 * power s t u 7 = 21 * power s t u 5 ^ 2 := by
  rw [show u= -(s+t) by linear_combination h]
  unfold power
  ring

theorem tenth (x y z₃ z₅ z₇ : K) :
    (2*z₃*y)*(2*z₇*x^2*y)+(2*z₅*x*y)^2/2 =
    (4*z₃*z₇+2*z₅^2)*x^2*y^2 := by ring

def A (a b c d : K) := 4*a*d+4*b*c
def B (a d : K) := (4*a*d+2*a^4)/3

theorem twelfth (x y a b c d : K) :
    (2*a*y)*(2*d*(x^3*y+y^3/3))+(2*b*x*y)*(2*c*x^2*y)+(2*a*y)^4/24 =
    A a b c d *x^3*y^2 + B a d*y^4 := by
  unfold A B
  ring

open ZetaBox in
theorem near_integers :
    9.0001 < A (value 2) (value 4) (value 6) (value 8) ∧
    A (value 2) (value 4) (value 6) (value 8) < 9.0004 ∧
    2.997 < B (value 2) (value 8) ∧ B (value 2) (value 8) < 2.999 := by
  have ha := s3
  have hb := s5
  have hc := s7
  have hd := s9
  have h2 : 0 < value 2 := by linarith
  have h4 : 0 < value 4 := by linarith
  have h6 : 0 < value 6 := by linarith
  have h8 : 0 < value 8 := by linarith
  unfold A B
  refine ⟨?_,?_,?_,?_⟩
  · apply lt_of_lt_of_le (b := 4*1.202042*1.00200839282 + 4*1.03692774*1.0083492773)
    · norm_num
    · gcongr <;> linarith
  · apply lt_of_le_of_lt (b := 4*1.202072*1.00200839283 + 4*1.03692777*1.0083492774)
    · gcongr <;> linarith
    · norm_num
  · apply lt_of_lt_of_le (b := (4*1.202042*1.00200839282 + 2*1.202042^4)/3)
    · norm_num
    · gcongr <;> linarith
  · apply lt_of_le_of_lt (b := (4*1.202072*1.00200839283 + 2*1.202072^4)/3)
    · gcongr <;> linarith
    · norm_num

def atAngle (z a b : K) := U z ^3*V z*a+V z ^3*b

theorem two_angles (a b : K) :
    let p := atAngle 0 a b
    let q := atAngle (1/4) a b
    a = (-9216/1225)*p + (65536/3675)*q ∧
    b = (140608/1225)*p - (147456/1225)*q := by
  dsimp [atAngle,U,V]
  constructor <;> ring

theorem six_words (p z : K) :
    let Z₂ := p^2/6
    let Z₄ := p^4/90
    let Z₆ := p^6/945
    let Z₁₅ := Z₆ - (Z₂*Z₄-Z₆) - (z^2-Z₆)/2
    let Z₂₂₂ := (Z₂^3-3*Z₂*Z₄+2*Z₆)/6
    3*Z₆-4*Z₁₅ = 2*z^2 ∧ Z₂₂₂=p^6/5040 ∧
    32/3*Z₂₂₂+4*((z^2-Z₆)/2) = 2*z^2 := by
  dsimp
  exact ⟨by ring, by ring, by ring⟩

def sixth (l₂ l₃ l₄ l₆ : K) := l₆+l₂*l₄+l₃^2/2+l₂^3/6

theorem open_six (p z : K) :
    sixth (2*(p^2/6)) (2*z) (4*(p^4/90)) (32/3*(p^6/945)) =
        2*z^2+61/1890*p^6 ∧ sixth 0 (4*z) 0 0 = 8*z^2 := by
  unfold sixth
  constructor <;> ring

theorem zero_mode (p z y : K) :
    2*z^2*y^3/3+4*(p^2/6)*z*y/3+4*(p^4/90)/y+4*(p^6/945)/(27*y^3) =
    (2*y^3/3)*z^2+(2*y/9)*p^2*z+(2/(45*y))*p^4+(4/(25515*y^3))*p^6 := by
  simp only [div_eq_mul_inv, mul_inv_rev]
  ring

def spectral (n : K) := n*(n-1)-12

theorem solve_source (p z : K) :
    spectral 3 * (2*z^2/3) = -(2*z)^2 ∧
    spectral 1 * (4*(p^2/6)*z/3) = -2 * (2*z) * (4*(p^2/6)) ∧
    spectral (-1) * (4*(p^4/90)) = -(4*(p^2/6))^2 ∧
    spectral (-3 : K) = 0 := by
  unfold spectral
  exact ⟨by ring, by ring, by ring, by ring⟩

def loc₁ (a b c : K) := 7*a+16*b+32*c
def loc₂ (a b c : K) := 112*a+272*b+512*c

omit [CharZero K] in
theorem undetected (a b c t : K) :
    loc₁ (a-32*t) b (c+7*t) = loc₁ a b c ∧
    loc₂ (a-32*t) b (c+7*t) = loc₂ a b c := by
  unfold loc₁ loc₂
  constructor <;> ring

theorem holography (a b c f : K) :
    (loc₁ a b c = 0 ∧ loc₂ a b c = -4*f ∧ c=f) ↔
    (a= -4*f ∧ b= -f/4 ∧ c=f) := by
  unfold loc₁ loc₂
  constructor
  · rintro ⟨h,g,rfl⟩
    exact ⟨by linear_combination (17/7)*h - (1/7)*g,
           by linear_combination (1/16)*g - h, rfl⟩
  · rintro ⟨rfl,rfl,rfl⟩
    exact ⟨by ring, by ring, rfl⟩

open MvPolynomial ZetaInterface

theorem four_terms {ι L : Type*} [Field L] [Algebra K L] {x : ι → L}
    (hx : AlgebraicIndependent K x) (i j : ι) (hij : i ≠ j)
    (a b c d : K) (h : algebraMap K L a * x j^2 + algebraMap K L b * x i^2 * x j +
    algebraMap K L c * x i^4 + algebraMap K L d * x i^6 = 0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  classical
  let P : MvPolynomial ι K :=
    C a * X j ^ 2 + C b * X i ^ 2 * X j + C c * X i ^ 4 + C d * X i ^ 6
  have hp : P=0 := (algebraicIndependent_iff_injective_aeval.mp hx) (by simpa [P] using h)
  have he (s t : K) : a*t^2 + b*s^2*t + c*s^4 + d*s^6 = 0 := by
    have := congrArg (aeval (fun k => if k=i then s else t)) hp
    simpa [P,hij.symm] using this
  have ha := he 0 1
  have hu := he 1 0
  have hv := he 2 0
  have hw := he 1 1
  refine ⟨?_,?_,?_,?_⟩
  · simpa using ha
  · linear_combination hw - ha - hu
  · linear_combination (4/3)*hu - (1/48)*hv
  · linear_combination (1/48)*hv - (1/3)*hu

theorem iib (H : OddInput) (a b c d : Alg)
    (h : algebraMap Alg ℂ a * odd 0^2 + algebraMap Alg ℂ b * (Real.pi:ℂ)^2 * odd 0 +
      algebraMap Alg ℂ c * (Real.pi:ℂ)^4 + algebraMap Alg ℂ d * (Real.pi:ℂ)^6 = 0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 :=
  four_terms H none (some 0) (by simp) a b c d h

end ATGNotes.Channels
