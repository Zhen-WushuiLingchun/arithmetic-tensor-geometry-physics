module

public import ATGNotes.ZetaBox
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Chapter 11: exact minimax problem on the *infinite* original tower.
The first four data are sums of Dirichlet series. Three distinct ordered
levels have nonnegative weights; a shorter list can be padded by zeroes.
The error criterion is the same absolute tolerance for all four entries. -/
@[expose] public noncomputable section
namespace ATGNotes.Resolution
open ZetaBox

def x (j : ℕ) : ℝ := 1 / (j:ℝ)^2
def f (i j k : ℕ) (u v w : ℝ) (n : ℕ) : ℝ :=
  u * x i ^ n + v * x j ^ n + w * x k ^ n

def Fits (i j k : ℕ) (u v w e : ℝ) :=
  ∀ n : ℕ, n < 4 → |f i j k u v w n - value (2*n+2)| ≤ e

def radius : ℝ := (-value 2 + 21*value 4 - 84*value 6 + 64*value 8)/170

theorem radius_bounds : 0.0000035 < radius ∧ radius < 0.0000039 := by
  unfold radius
  constructor <;> linarith [s3, s5, s7, s9]

def factor (a : ℝ) (i : ℕ) := 1-a*x i
def test (a b c : ℝ) (i : ℕ) := factor a i * factor b i * factor c i

theorem smaller {i j : ℕ} (hi : 0 < i) (hij : i ≤ j) : 0 ≤ factor ((i:ℝ)^2) j := by
  have hp : (0:ℝ) < j := by exact_mod_cast hi.trans_le hij
  have h : (i:ℝ) ≤ j := by exact_mod_cast hij
  unfold factor x
  rw [mul_one_div]
  exact sub_nonneg.mpr ((div_le_one (by positivity)).mpr (by gcongr))

theorem expand (i j k : ℕ) (u v w a b c : ℝ) :
    u*test a b c i + v*test a b c j + w*test a b c k =
    f i j k u v w 0 - (a+b+c)*f i j k u v w 1 +
    (a*b+a*c+b*c)*f i j k u v w 2 - a*b*c*f i j k u v w 3 := by
  unfold f test factor
  ring

theorem signs {a b c u v w : ℝ} {i j k : ℕ}
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (hi : 0 ≤ test a b c i) (hj : 0 ≤ test a b c j) (hk : 0 ≤ test a b c k) :
    0 ≤ f i j k u v w 0 - (a+b+c)*f i j k u v w 1 +
      (a*b+a*c+b*c)*f i j k u v w 2 - a*b*c*f i j k u v w 3 := by
  rw [← expand]
  exact add_nonneg (add_nonneg (mul_nonneg hu hi) (mul_nonneg hv hj)) (mul_nonneg hw hk)

theorem test1 {i : ℕ} (hi : 2 ≤ i) : 0 ≤ test 4 0 0 i := by
  have h := smaller (by decide : 0 < 2) hi
  norm_num [test] at *
  simpa only [factor, zero_mul, sub_zero, mul_one] using h

theorem test2 {j : ℕ} (hj : 3 ≤ j) : 0 ≤ test 1 9 0 j := by
  have h1 := smaller (by decide : 0 < 1) (show 1 ≤ j by omega)
  have h2 := smaller (by decide : 0 < 3) hj
  norm_num at h1 h2
  simpa [test, factor] using mul_nonneg h1 h2

theorem test3 {k : ℕ} (hk : 5 ≤ k) : 0 ≤ test 1 4 25 k := by
  have h1 := smaller (by decide : 0 < 1) (show 1 ≤ k by omega)
  have h2 := smaller (by decide : 0 < 2) (show 2 ≤ k by omega)
  have h3 := smaller (by decide : 0 < 5) hk
  norm_num at h1 h2 h3
  exact mul_nonneg (mul_nonneg h1 h2) h3

theorem optimal {i j k : ℕ} (hi : 1 ≤ i) (hij : i < j) (hjk : j < k)
    {u v w e : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (h : Fits i j k u v w e) (he : e ≤ radius) :
    i = 1 ∧ j = 2 ∧ k = 4 ∧ e = radius := by
  have ha := abs_le.mp (h 0 (by decide))
  have hb := abs_le.mp (h 1 (by decide))
  have hc := abs_le.mp (h 2 (by decide))
  have hd := abs_le.mp (h 3 (by decide))
  norm_num at ha hb hc hd
  have small := he.trans radius_bounds.2.le
  have one : i = 1 := by
    by_contra hn
    have p := signs hu hv hw (test1 (i:=i) (by omega))
      (test1 (i:=j) (by omega)) (test1 (i:=k) (by omega))
    linarith only [p, ha, hb, small, s3, s5]
  subst i
  have two : j = 2 := by
    by_contra hn
    have p := signs hu hv hw (show 0 ≤ test 1 9 0 1 by norm_num [test, factor, x])
      (test2 (j:=j) (by omega)) (test2 (j:=k) (by omega))
    linarith only [p, ha, hb, hc, small, s3, s5, s7]
  subst j
  have top : k ≤ 4 := by
    by_contra hn
    have p := signs hu hv hw (show 0 ≤ test 1 4 25 1 by norm_num [test, factor, x])
      (show 0 ≤ test 1 4 25 2 by norm_num [test, factor, x]) (test3 (k:=k) (by omega))
    linarith only [p, ha, hb, hc, hd, small, s3, s5, s7, s9]
  have four : k = 4 := by
    by_contra hn
    have : k = 3 := by omega
    subst k
    have p := expand 1 2 3 u v w 1 4 9
    norm_num [test, factor, x] at p
    linarith only [p, ha, hb, hc, hd, small, s3, s5, s7, s9]
  subst k
  refine ⟨rfl,rfl,rfl,le_antisymm he ?_⟩
  have p := expand 1 2 4 u v w 1 4 16
  norm_num [test, factor, x] at p
  unfold radius
  linarith only [p, ha, hb, hc, hd]

def a : ℝ := value 2 + radius
def b : ℝ := value 4 - radius
def c : ℝ := value 6 + radius

def w1 : ℝ := (a-20*b+64*c)/45
def w2 : ℝ := (-4*a+68*b-64*c)/9
def w4 : ℝ := (64*a-320*b+256*c)/45

theorem exact_fit : 0 < w1 ∧ 0 < w2 ∧ 0 < w4 ∧ Fits 1 2 4 w1 w2 w4 radius := by
  have h : 0 ≤ radius := by linarith [radius_bounds]
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold w1 a b c; linarith [radius_bounds, s3, s5, s7]
  · unfold w2 a b c; linarith [radius_bounds, s3, s5, s7]
  · unfold w4 a b c; linarith [radius_bounds, s3, s5, s7]
  · intro n hn
    have : n=0 ∨ n=1 ∨ n=2 ∨ n=3 := by omega
    rcases this with rfl|rfl|rfl|rfl
    all_goals
      rw [abs_le]
      norm_num [f, x, w1, w2, w4, a, b, c]
      unfold radius at *
      constructor <;> linarith

theorem unique_optimum {i j k : ℕ} (hi : 1 ≤ i) (hij : i < j) (hjk : j < k)
    {u v w e : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (h : Fits i j k u v w e) (he : e ≤ radius) :
    (i,j,k) = (1,2,4) ∧ e = radius ∧ (u,v,w) = (w1,w2,w4) := by
  obtain ⟨rfl, rfl, rfl, rfl⟩ := optimal hi hij hjk hu hv hw h he
  have ha := abs_le.mp (h 0 (by decide))
  have hb := abs_le.mp (h 1 (by decide))
  have hc := abs_le.mp (h 2 (by decide))
  have hd := abs_le.mp (h 3 (by decide))
  norm_num [f, x, radius] at ha hb hc hd
  refine ⟨rfl, rfl, Prod.ext ?_ (Prod.ext ?_ ?_)⟩
  all_goals
    simp only [w1,w2,w4,a,b,c,radius]
    linarith only [ha, hb, hc, hd]

end ATGNotes.Resolution
