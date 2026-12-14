module

public import ATGNotes.PositiveMoments
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Real-variable comparison in the pending Mathieu note. All integral
representations, integrability, boundary limits and the order of the
two Wronskians are explicit inputs, not consequences of this file. -/
@[expose] public noncomputable section
namespace ATGNotes.ThermalKernel
open Real Set MeasureTheory Filter

def soft (x : ℝ) := log (1+exp (-x))
def reciprocal (x : ℝ) := (1+exp x)*soft x

theorem soft_pos (x : ℝ) : 0 < soft x :=
  log_pos (lt_add_of_pos_right _ (exp_pos _))

theorem soft_anti : StrictAnti soft := by
  intro x y h
  exact log_lt_log (by positivity) (add_lt_add_right (exp_lt_exp.mpr (neg_lt_neg h)) _)

theorem reverse (x : ℝ) : soft (-x) = x + soft x := by
  unfold soft
  rw [neg_neg,show 1+exp x=exp x*(1+exp (-x)) by
    rw [mul_add,mul_one,← exp_add,add_neg_cancel,exp_zero,add_comm],
    log_mul (exp_pos _).ne' (by positivity),log_exp]

theorem difference {x m : ℝ} (q : ℝ) (h : m ≤ 0) (hx : m ≤ x) :
    m ≤ soft q-soft (q+x) := by
  have e := soft_anti.antitone (show q+m ≤ q+x by linarith)
  have d := soft_anti.antitone (show -q ≤ -(q+m) by linarith)
  rw [reverse,reverse] at d
  linarith

theorem soft_deriv (q : ℝ) : HasDerivAt soft (-1/(1+exp q)) q := by
  have u := ((hasDerivAt_const q (1:ℝ)).fun_add (hasDerivAt_id' q).neg.exp).log (by
    exact ne_of_gt (show 0<1+exp (-q) by positivity))
  convert u using 1
  · rfl
  simp only [Pi.neg_apply,exp_neg]
  have h := exp_pos q
  field_simp
  ring

theorem reciprocal_pos (x : ℝ) : 0 < reciprocal x :=
  mul_pos (by positivity) (soft_pos _)

theorem reciprocal_anti : StrictAnti reciprocal := by
  apply strictAnti_of_deriv_neg
  intro q
  have h := ((hasDerivAt_const q (1:ℝ)).fun_add (hasDerivAt_exp q)).fun_mul (soft_deriv q)
  unfold reciprocal
  rw [h.deriv, zero_add,mul_div_cancel₀ _ (by positivity : 1+exp q≠0)]
  have ht : soft q < exp (-q) := by
    have he := exp_pos (-q)
    have e := log_lt_sub_one_of_pos (show 0<1+exp (-q) by positivity) (by linarith)
    unfold soft
    linarith
  have e := mul_lt_mul_of_pos_left ht (exp_pos q)
  rw [← exp_add,add_neg_cancel,exp_zero] at e
  linarith

theorem log_soft (q : ℝ) :
    HasDerivAt (fun x => log (soft x)) (-1/reciprocal q) q := by
  convert (soft_deriv q).log (soft_pos q).ne' using 1
  rw [reciprocal,div_div]

theorem shift_log {d : ℝ} (hd : 0 < d) :
    StrictMono (fun q => log (soft q)-log (soft (q+d))) := by
  apply strictMono_of_deriv_pos
  intro q
  have shift : HasDerivAt (fun x : ℝ => x+d) 1 q := (hasDerivAt_id' q).add_const _
  have j : HasDerivAt (fun x => log (soft (x+d))) (-1/reciprocal (q+d)*1) q :=
    HasDerivAt.comp (h₂ := fun y => log (soft y)) q (log_soft (q+d)) shift
  rw [((log_soft q).fun_sub j).deriv,mul_one,neg_div,neg_div,sub_pos,neg_lt_neg_iff]
  exact div_lt_div_of_pos_left one_pos (reciprocal_pos _)
    (reciprocal_anti (lt_add_of_pos_right _ hd))

theorem ratio {x y a b : ℝ} (h : x < y) (ha : 0 < a) (hb : a ≤ b) :
    soft x/soft (x+a) < soft y/soft (y+b) := by
  have key : log (soft x/soft (x+a)) < log (soft y/soft (y+b)) := by
    rw [log_div (soft_pos _).ne' (soft_pos _).ne',log_div (soft_pos _).ne' (soft_pos _).ne']
    have u := Real.strictMonoOn_log.monotoneOn (soft_pos (y+b)) (soft_pos (y+a))
      (soft_anti.antitone (show y+a ≤ y+b by linarith))
    exact (shift_log ha h).trans_le (sub_le_sub_left u _)
  exact (Real.strictMonoOn_log.lt_iff_lt
    (div_pos (soft_pos _) (soft_pos _)) (div_pos (soft_pos _) (soft_pos _))).mp key

/-- One application of the integral equation for a positive translation. -/
def shifted (u v q : ℝ → ℝ) (K : ℝ → ℝ → ℝ) : Prop :=
  ∀ t, 0 ≤ K t ∧ Integrable (K t) ∧ (∫ s, K t s) = 1 ∧
    Integrable (fun s => K t s*(soft (q s)-soft (q s+v s))) ∧
    (∫ s, K t s*(soft (q s)-soft (q s+v s))) < u t

theorem push {u v q : ℝ → ℝ} {K : ℝ → ℝ → ℝ} (eqn : shifted u v q K)
    {m : ℝ} (hm : m ≤ 0) (hv : ∀ x, m ≤ v x) (t : ℝ) : m < u t := by
  obtain ⟨hp,hi,hn,hf,he⟩ := eqn t
  have h := integral_mono (hi.const_mul m) hf (fun s => show m*K t s ≤ _ from by
    rw [mul_comm m]
    exact mul_le_mul_of_nonneg_left (difference (q s) hm (hv s)) (hp s))
  rw [integral_const_mul,hn,mul_one] at h
  exact h.trans_lt he

def tails (u : ℝ → ℝ) :=
  Tendsto u atBot (nhds 0) ∧ Tendsto u atTop atTop

theorem lower {u : ℝ → ℝ} (h : tails u) {m : ℝ} (hm : m < 0) :
    ∀ᶠ x in cocompact ℝ, m ≤ u x := by
  rw [cocompact_eq_atBot_atTop,eventually_sup]
  exact ⟨h.1.eventually (le_mem_nhds hm), h.2.eventually (eventually_ge_atTop m)⟩

theorem compare {u v q r : ℝ → ℝ} {K : ℝ → ℝ → ℝ} (hu : shifted u v q K)
    (hv : shifted v u r K) (cu : Continuous u) (cv : Continuous v)
    (tu : tails u) (tv : tails v) : ∀ t, 0 < u t ∧ 0 < v t := by
  let f (x : ℝ) := min (u x) (v x)
  have nn (t : ℝ) : 0 ≤ f t := by
    by_contra! h
    have e : ∀ᶠ x in cocompact ℝ, f t ≤ f x :=
      ((lower tu h).and (lower tv h)).mono fun _ hx => le_min hx.1 hx.2
    obtain ⟨s,hs⟩ := (cu.min cv).exists_forall_le' t e
    have hm : f s ≤ 0 := (hs t).trans h.le
    have a := push hu hm (fun x => (hs x).trans (min_le_right _ _)) s
    have b := push hv hm (fun x => (hs x).trans (min_le_left _ _)) s
    exact (lt_irrefl (f s)) (lt_min a b)
  exact fun t => ⟨push hu le_rfl (fun x => (nn x).trans (min_le_right _ _)) t,
    push hv le_rfl (fun x => (nn x).trans (min_le_left _ _)) t⟩

def delta (p : ℝ → ℝ) (a t : ℝ) := p (t+a)-p t

theorem strict {p q : ℝ → ℝ} {K : ℝ → ℝ → ℝ}
    (cp : Continuous p) (cq : Continuous q)
    (eqn : ∀ a, 0 < a →
      shifted (delta p a) (delta q a) q K ∧ shifted (delta q a) (delta p a) p K ∧
      tails (delta p a) ∧ tails (delta q a)) : StrictMono p ∧ StrictMono q := by
  have h (x y : ℝ) (hy : x < y) : p x < p y ∧ q x < q y := by
    obtain ⟨a,b,c,d⟩ := eqn (y-x) (sub_pos.mpr hy)
    have e := compare a b ((cp.comp (continuous_id.add continuous_const)).sub cp)
      ((cq.comp (continuous_id.add continuous_const)).sub cq) c d x
    simpa [delta] using e
  exact ⟨fun x y hxy => (h x y hxy).1, fun x y hxy => (h x y hxy).2⟩

def integralTerm (f : ℝ → ℝ) (x y : ℝ) := f y/(x^2+y^2)

theorem spacing {D f : ℝ → ℝ} {b : ℝ}
    (hd : ∀ x, 0 < x → 0 < D x) (hf : ∀ y, 0 < y → 0 ≤ f y)
    (hi : ∀ x, 0 < x → IntegrableOn (integralTerm f x) (Ioi (0:ℝ)))
    (he : ∀ x, 0 < x → D x/x = b-PositiveMoments.mass (integralTerm f x)) :
    StrictMonoOn D (Ioi (0:ℝ)) := by
  intro x hx z hz h
  change 0 < x at hx
  change 0 < z at hz
  have a : PositiveMoments.mass (integralTerm f z) ≤
      PositiveMoments.mass (integralTerm f x) := by
    apply integral_mono_ae (hi z hz) (hi x hx)
    apply (ae_restrict_mem measurableSet_Ioi).mono
    intro y hy
    exact div_le_div_of_nonneg_left (hf y hy) (by positivity)
      (add_le_add_left (pow_le_pow_left₀ hx.le h.le 2) _)
  have q : D x/x ≤ D z/z := by rw [he x hx,he z hz]; exact sub_le_sub_left a _
  have m := (div_le_div_iff₀ hx hz).mp q
  exact lt_of_mul_lt_mul_right ((mul_lt_mul_of_pos_left h (hd x hx)).trans_le m) hx.le

theorem densities {p q : ℝ → ℝ} (u : StrictMono p)
    (h : ∀ x, 0 < x → p (log x) < q (log x))
    (d : StrictMonoOn (fun x => q (log x)-p (log x)) (Ioi (0:ℝ))) :
    StrictMonoOn (fun x => soft (p (log x))/soft (q (log x))) (Ioi (0:ℝ)) := by
  intro x hx y hy hxy
  have e := ratio (u (log_lt_log hx hxy)) (sub_pos.mpr (h x hx)) (d hx hy hxy).le
  simpa using e

def wr (z dz y dy : ℝ → ℝ) (x : ℝ) := z x*dy x-dz x*y x

/-- A comparison on the whole real axis. q₁ - q₂ can be taken to be
4 u k². The normalization of the recessive solution fixes the limit 1. -/
theorem recessive {y z dy dz q₁ q₂ : ℝ → ℝ}
    (hy : ∀ x, HasDerivAt y (dy x) x) (hz : ∀ x, HasDerivAt z (dz x) x)
    (ey : ∀ x, HasDerivAt dy (q₁ x*y x) x) (ez : ∀ x, HasDerivAt dz (q₂ x*z x) x)
    (py : ∀ x, 0 < y x) (pz : ∀ x, 0 < z x) (nz : dz 0 < 0)
    (hq : ∀ x, q₂ x < q₁ x)
    (hw : Tendsto (wr z dz y dy) atTop (nhds 0))
    (hlim : Tendsto (fun x => y x/z x) atTop (nhds 1)) :
    0 < -z 0*dz 0 ∧ -z 0*dz 0 < -y 0*dy 0 := by
  have hm : StrictMono (wr z dz y dy) := by
    apply strictMono_of_deriv_pos
    intro x
    unfold wr
    rw [(((hz x).fun_mul (ey x)).fun_sub ((ez x).fun_mul (hy x))).deriv]
    have u := mul_pos (mul_pos (sub_pos.mpr (hq x)) (pz x)) (py x)
    linarith
  have neg (x : ℝ) : wr z dz y dy x < 0 := by
    have h : wr z dz y dy (x+1) ≤ 0 := ge_of_tendsto hw
      ((eventually_ge_atTop (x+1)).mono fun t ht => hm.monotone ht)
    exact (hm (lt_add_one x)).trans_le h
  have hq' : StrictAnti (fun x => y x/z x) := by
    apply strictAnti_of_deriv_neg
    intro x
    rw [((hy x).fun_div (hz x) (pz x).ne').deriv]
    apply div_neg_of_neg_of_pos _ (sq_pos_of_pos (pz x))
    have h := neg x
    unfold wr at h
    linarith
  have h10 : 1 ≤ y 1/z 1 := le_of_tendsto hlim
    ((eventually_ge_atTop (1:ℝ)).mono fun _ ht => hq'.antitone ht)
  have gt := (one_lt_div (pz 0)).mp (h10.trans_lt (hq' zero_lt_one))
  have hn := neg 0
  unfold wr at hn
  have nd : dy 0 < dz 0 := by
    apply lt_of_mul_lt_mul_left _ (pz 0).le
    have i := mul_lt_mul_of_neg_left gt nz
    linarith
  rw [neg_mul,neg_mul]
  exact ⟨neg_pos.mpr (mul_neg_of_pos_of_neg (pz 0) nz),
    neg_lt_neg ((mul_lt_mul_of_pos_left nd (py 0)).trans (mul_lt_mul_of_neg_right gt nz))⟩

end ATGNotes.ThermalKernel
