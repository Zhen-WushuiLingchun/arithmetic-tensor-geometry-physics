"""Chapter 14. First hits certified by integer and rational intervals.
The checks at the end separately use explicit purifications and random observables.
"""
from fractions import Fraction as Q
from math import factorial, log, sin, pi

import numpy as np

if not __debug__:
    raise RuntimeError("run without -O")

S = 1 << 96


def log_box(k, n=42):
    """log((k+1)/(k-1)) by atanh(1/k), with geometric remainder."""
    x = Q(1, k)
    a = sum(2*x**(2*i+1)/(2*i+1) for i in range(n))
    return a, a+2*x**(2*n+1)/((2*n+1)*(1-x*x))


def slope():
    a, b = log_box(3)
    c, d = log_box(5)
    p = (1+c/b)*S
    A = p.numerator // p.denominator
    assert A+1 > (1+d/a)*S
    return A


def record_minima(end):
    """List all decreasing records, excluding ties by disjoint intervals."""
    A = slope()
    best_lo, best_hi = S, S
    for q in range(1, end+1):
        u = (q*A) % S
        x = min(u, S-u)
        # Distance to Z is 1-Lipschitz.
        lo, hi = x-q, x+q
        if lo > best_hi:
            continue
        assert hi < best_lo and lo > 0 and 2*hi < S
        best_lo, best_hi = lo, hi
        yield q, Q(lo, S), Q(hi, S)


def alternating(x, n):
    return sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(n+1))


def floor_scaled(x):
    return x.numerator*S // x.denominator


def echo_box(lo, hi, N):
    # Archimedean/continued fraction bounds for pi. All records have x<0.42.
    assert hi < Q(42, 100)
    l = alternating(Q(333, 106)*lo, 7)
    h = alternating(Q(355, 113)*hi, 8)
    a = floor_scaled(1-Q(3, 4)*h*h)
    b = floor_scaled(1-Q(3, 4)*l*l)+1
    assert 0 <= a <= b <= S
    # Repeated squaring for N=4^j. Round down/up with denominator S.
    while N > 1:
        assert N % 2 == 0
        a, b = a*a//S, (b*b+S-1)//S
        N //= 2
    return Q(a, S), Q(b, S)


def hits(records, N):
    e, w = None, None
    for q, lo, hi in records:
        if e is None:
            a, b = echo_box(lo, hi, N)
            if a >= Q(13, 16):
                e = q
            else:
                assert b < Q(13, 16)
        if w is None:
            if 6*N*hi <= 1:
                w = q
            else:
                assert 6*N*lo > 1
        if e is not None and w is not None:
            return e, w
    raise RuntimeError("Increase scan length")


def explicit():
    """Use the actual 2^k by 2^k matrices in the purification, no phase counts."""
    rng = np.random.default_rng(3214)
    for r, s in [(2, 3), (2, 5), (3, 15)]:
        for count in range(1, 5):
            v = np.array([1.])
            for ratio in (r,)+(s,)*count:
                v = np.kron(v, np.array([ratio, 1])/(1+ratio))
            om = np.diag(np.sqrt(v))
            for q in [1, 2, 5, 12, 53]:
                t = 2*pi*q/log(r)
                U = np.diag(np.exp(1j*t*np.log(v)))
                X = rng.standard_normal(om.shape)+1j*rng.standard_normal(om.shape)
                X /= np.linalg.norm(X, 2)
                assert np.linalg.norm(U@om@U.conj().T-om) < 1.e-12
                prob = abs(np.vdot(om, U@om))**2
                angle = q*log(s)/log(r)
                x = abs(angle-round(angle))
                pred = (1-4*s*sin(pi*x)**2/(1+s)**2)**count
                assert abs(pred-prob) < 2.e-12
                errors = abs(U.diagonal()[:, None]-U.diagonal()[None, :])
                if 2*x*count <= 1:
                    norm = 2*sin(pi*x*count)
                    assert abs(errors.max()-norm) < 2.e-12
                    assert np.linalg.norm(U@X@U.conj().T-X, 2) < norm+2.e-12
                else:
                    assert errors.max() >= 2**.5-2.e-12
                assert (errors.max() <= 1) == (6*count*x <= 1)


def first_hits():
    records = list(record_minima(200000))
    expected = [(5, 5), (5, 12), (12, 53), (12, 306), (53, 665),
                (53, 665), (306, 15601), (665, 79335), (665, 190537)]
    print(" N      left       algebra")
    for j, pair in enumerate(expected):
        N = 4**j
        e, w = hits(records, N)
        assert (e, w) == pair
        print(f"{N:6d}  {e:6d}  {w:10d}")


if __name__ == "__main__":
    explicit()
    first_hits()
