module

public import ATGNotes.Periods
public import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! The seven-cycle. The trace identities are polynomial certificates.
'first' uses the integer numerator recurrence for samples 14, 28, ... only.
The proof excluding earlier nonmultiples of 14 is given in the text. -/
@[expose] public noncomputable section
namespace ATGNotes.Seven

def phi (z : ℂ) := 1 + z + z^2 + z^3 + z^4 + z^5 + z^6
def b (z : ℂ) := 1+z+z^2+z^5

theorem root (z : ℂ) (h : phi z = 0) :
    b z ^2 - (z-z^6)*b z - 2 = 0 := by
  unfold b
  unfold phi at h
  linear_combination (z^5-z^3+z^2+2*z-1) * h

theorem rotate (z : ℂ) (h : phi z = 0) :
    1+z^2+z^4+z^3 = z^2*b z := by
  unfold b
  unfold phi at h
  linear_combination (1-z)*h

theorem reverse (z : ℂ) (h : phi z = 0) :
    b z*(1+z^3+z^6+z)=2*z := by
  unfold b
  unfold phi at h
  linear_combination (z^5-z^4+2*z^2-z+1)*h

/-- Trace of the powers of a two by two block of determinant four. -/
def trPower (w : ℂ) : ℕ → ℂ
  | 0 => 2
  | 1 => w
  | k+2 => w * trPower w (k+1) - 4 * trPower w k

theorem trace_seven (w : ℂ) (h : w^3-5*w^2+6*w-1=0) :
    trPower w 7 = -87 := by
  simp only [trPower]
  linear_combination (w+3)*(w^3+2*w^2-15*w-29)*h

theorem common (z : ℂ) (h : phi z = 0) :
    trPower (2+z+z^6) 7 = -87 := by
  apply trace_seven
  unfold phi at h
  linear_combination (z^12-z^11+3*z^7-2*z^6-z^4+3*z^2-z-1)*h

/-- One unnormalized step, cyclic order 0,...,6, on both rails. -/
abbrev Rails := List ℤ × List ℤ

def step (v : Rails) : Rails :=
  let p := List.zipWith (· + ·) v.1 v.2
  let q := List.zipWith (· - ·) v.1 v.2
  (p.rotate 6, q.rotate 1)

def seed : Rails := ([1,0,0,0,0,0,0], [0,0,0,0,0,0,0])
def after (n : ℕ) : Rails := (step^[n]) seed

set_option maxRecDepth 4096 in
set_option maxHeartbeats 1200000 in
theorem table : after 14 = ([-19,56,21,49,0,28,-7], [-21,63,14,-14,-63,21,0]) := by
  decide +kernel

def first (k : ℕ) : ℕ → ℕ → ℤ → ℤ → ℤ → ℤ → ℤ → ℕ
  | 0, _, _, _, _, _, _ => 0
  | n+1, q, a, b, c, d, s =>
    if 10^k * (s*s-c*c-d*d) ≤ s*s then q else
    first k n (q+1) c d (49*s-87*c-16384*a) (-87*d-16384*b) (128*s)

def wait14 (k n : ℕ) := 14 * first k n 1 1 0 (-19) (-21) 128

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2600000 in
theorem precise : wait14 3 154 = 2156 ∧ wait14 4 154 = 2156 := by
  decide +kernel

theorem odd_gap (s c d : ℝ)
    (h : c^2-s^2 = d^2/2) (hc : 0 < c) (hc' : c ≤ 1)
    (hs : 0 ≤ s) (hs' : s ≤ c) (hd : 4/7 ≤ d) :
    8/2401 ≤ 2*(1-s/c)/49 := by
  have he : (c-s)*(c+s) = d^2/2 := by nlinarith
  have ha : 8/49 ≤ 2*(c-s) := by nlinarith
  field_simp
  linarith

theorem even_gap (D L : ℝ) (hD : 2/7 ≤ D) (hL : 2*D^2/49 ≤ L) :
    8/2401 ≤ L := by nlinarith

/-- Three sites. Erase the origin after each previous reading in the
second experiment. The final origin amplitudes in both cases omit √(2^5). -/
def short (v : Rails) : Rails :=
  ((List.zipWith (· + ·) v.1 v.2).rotate 2, (List.zipWith (· - ·) v.1 v.2).rotate 1)
def erase (v : Rails) : Rails := (0::v.1.tail, 0::v.2.tail)
def init3 : Rails := ([1,0,0],[0,0,0])

theorem measured :
    (short^[5]) init3 = ([3,0,1],[3,3,-2]) ∧
    short (((erase ∘ short)^[4]) init3) = ([1,0,-1],[1,1,0]) := by
  decide +kernel

end ATGNotes.Seven
