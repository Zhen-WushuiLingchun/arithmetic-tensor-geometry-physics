"""Research note on a multi-frequency modular return.
The enumeration is a diagnostic, separate from the certified two-clock table.
"""
from itertools import combinations, product
from math import log, pi, sin
import sympy as sp
import numpy as np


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
    finite()
    infinite()
