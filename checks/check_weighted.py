"""Research note on a multi-frequency modular return.
All six continuous first arrivals and locked times have rational checks.
The floating search and growing-family products are diagnostics.
"""
from itertools import combinations, product
from math import log, pi, sin
import sympy as sp
import numpy as np
from pathlib import Path
from fractions import Fraction as Q
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_modular import log_box, S, floor_scaled

if not __debug__:
    raise RuntimeError("run without -O")


def pi_interval():
    # tan(4 atan(1/5)-atan(1/239))=1, with angle in (0,pi/2).
    def arctan(b):
        a = sum(Q((-1)**j,(2*j+1)*b**(2*j+1)) for j in range(32))
        return a, a + Q(1,65*b**65)
    a,b = arctan(5)
    c,d = arctan(239)
    return 16*a-4*d,16*b-4*c


def certify_first(l,r,m):
    # x in [l,r], distance to nearest integer is 1-Lipschitz.
    a = floor_scaled(l)
    assert r*S <= a+1
    for q in range(1,100000):
        v = q*a % S
        d = min(v,S-v)
        if 6*m*(d-q) > S:
            continue
        assert 6*m*(d+q) < S
        return q
    raise ArithmeticError("no certified first hit")


def certified():
    # t>=1, continuous vs locking r=2. alpha=log(2)/log(6).
    l2,h2 = log_box(3)
    l32,h32 = log_box(5)
    l6,h6 = 2*l2+l32, 2*h2+h32
    lp,hp = pi_interval()
    L,H = l2/h6,h2/l6
    assert 0 < L < H < 1
    # slope in check_modular uses log(3)/log(2)=1+log(3/2)/log(2)
    def place(a,b):
        assert a < b and (a*10**8)//1 == (b*10**8)//1
        v = (a*10**8)//1
        return f"{v//10**8}.{v%10**8:08d}"
    expected=[(31,53),(31,306),(31,665),(137,665),(137,665),(137,15601)]
    for n,pair in zip([2,3,4,5,6,8],expected,strict=True):
        m,k = n**2,n**4
        # Dominant term k: min in a cell at the integer in units t*f6.
        assert k>max(n,m) and l6/(2*hp)>Q(1,6*k)
        q=certify_first(L,H,n+m)
        lock=certify_first(1+l32/h2,1+h32/l2,m+k)
        assert (q,lock)==pair
        # At q, q*alpha is just below integer p. On the left all viable
        # times are q-u, 0<=u<=1/(6k), and no branch change occurs.
        p=round(q*L)
        dl,dh=p-q*H,p-q*L
        assert (1-L)/(6*k)<dl<=dh and dh+H/(6*k)<Q(1,2)
        el=(Q(1,6)-(n+m)*dh)/(k-m+(n+m)*H)
        eh=(Q(1,6)-(n+m)*dl)/(k-m+(n+m)*L)
        assert 0 < el < eh < Q(1,6*k)
        a,b = 2*lp*(q-eh)/h6, 2*hp*(q-el)/l6
        assert 1<a<b
        print(f"cert N={n}, q6={q}, p={p}, q2={lock}: lower decimals",
              place(a,b),place(2*lp*lock/h2,2*hp*lock/l2))


def weights(rs, exps, anchor=None):
    primes = sorted(set().union(*(sp.factorint(r).keys() for r in rs)))
    rows = sp.Matrix([[sp.factorint(r).get(p, 0) for p in primes] for r in rs])
    ind = sorted(range(len(rs)), key=lambda j: -exps[j])
    if anchor is None:
        anchor = ind[0]
    sel = [anchor]
    for i in ind:
        if rows[sel+[i], :].rank() > len(sel):
            sel.append(i)
    assert len(sel) == rows.rank()
    d = sum(exps[i] for i in sel[1:])
    assert d == max(sum(exps[i] for i in B if i != anchor)
                    for B in combinations(ind, rows.rank())
                    if anchor in B and rows[list(B), :].rank() == len(B))
    return d


def finite():
    # Independent direct optimisation of a few continuous recurrence windows:
    # the whole-algebra condition is sum_j m_j ||t log r_j/(2 pi)|| <= 1/6.
    # Check every piecewise linear minimum. A minimum can occur at a cusp
    # or at the fixed left end, since poles at half-integers point downwards.
    rs = (2, 3, 6)
    a = (1, 2, 4)
    assert [weights(rs, a, k) for k in range(3)] == [4, 4, 2]
    assert weights((2, 3, 5), a) == 3
    assert weights((2, 4, 8), a) == 0
    assert weights((2, 3, 5, 15), (1, 1, 2, 3), 0) == 5
    f = np.log(rs)/(2*pi)
    for n in (2, 3, 4, 5, 6, 8):
        m = np.array([n**i for i in a])
        def val(t):
            x = np.asarray(t)[..., None]*f
            return abs(x-np.rint(x))@m
        assert val(1.) > 1/6
        def first(i):
            times = np.arange(1, 50000)/f[i]
            good = np.flatnonzero(val(times) < 1/6)
            return times[good[0]] if len(good) else np.inf
        times = [first(i) for i in range(3)]
        t = min(times)
        # Weighted median is a multiple of the third wavelength for this family.
        assert np.isfinite(t) and t == times[2]
        left, right = t-0.5/(m@f), t
        assert val(left) > 1/6
        for _ in range(50):
            mid = (left+right)/2
            if val(mid) < 1/6:
                right = mid
            else:
                left = mid
        assert 0 <= t-right <= 1/(6*m[2]*f[2])+1e-10
        print(n, "threshold time %.8f, clock-2 lock %.8f" % (right, times[0]))
    # Compare some small arbitrary products against enumeration of all coherences.
    for ms in [(1, 2, 4), (2, 2, 2), (1, 1, 1)]:
        k = np.array(list(product(*(range(-m, m+1) for m in ms))))
        for t in np.r_[np.linspace(0, 1, 200), np.linspace(1, 10000, 900)]:
            x = t*f
            criterion = abs(x-np.rint(x))@ms
            chords = 2*abs(np.sin(pi*(k@x)))
            assert (max(chords) <= 1) == (criterion <= 1/6)


def infinite():
    # Fixed nonzero t gives a bounded oscillation in log F_N + 2 log N.
    # A shrinking t tests the central peak. Direct Gibbs products, then
    # compute the predicted coefficient independently from the variance.
    t = 1.25
    lo = 1
    osc = []
    for N in (2**10, 2**14, 2**18, 2**22):
        j = np.arange(2, N+1, dtype=np.float64)
        E = np.log(j)
        p = 1/(1+j)
        w = p*(1-p)
        L = log(N)
        def loss(t):
            return np.log1p(-4*w*np.sin(t*E/2)**2).sum()
        osc.append(loss(t) + 2*L - 2*sin(t*L)/t)
        variance = (w*E**2).sum()
        assert abs(variance - L**3/3) < 5
        peak = loss(1/L**1.5)
        assert abs(peak+1/3) < lo
        lo = abs(peak+1/3)
        print("N=%d, constant=%+.9f, log peak=%+.8f, ratio=%.7f" %
              (N, osc[-1], peak, variance/L**3))
    assert abs(osc[-1]-osc[-2]) < 1.e-4 and lo < 0.01


if __name__ == "__main__":
    certified()
    finite()
    infinite()
