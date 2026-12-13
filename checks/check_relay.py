"""Finite witnesses for the relay chapter. All ranks in swap_tests use rational arithmetic."""
from __future__ import annotations
from itertools import combinations_with_replacement
from math import sqrt
import numpy as np
import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O")


def swap_tests():
    # Distinct tests: rank of a concrete factorization, readout success via its norm,
    # and a search through reciprocal spectra including nonreal and singular examples.
    total = 0
    for m in range(1, 6):
        for n in range(1, 6):
            D = m*n
            for s in range(min(m, n)+1):
                W = sp.zeros(D)
                for i in range(s):
                    for j in range(s):
                        W[n*i+j, n*j+i] = 1
                Wtab = sp.Matrix(D, D, lambda a, b:
                                 W[n*(a//n)+b%n, n*(b//n)+a%n])
                H = sp.eye(D) - W
                assert Wtab.rank() == int(s > 0)
                assert H.rank() == D-s*(s+1)//2
                assert W.norm() == s
                assert H.norm() == sp.sqrt(D+s*s-2*s)
                if H.norm() != 0 and s:
                    x, y = H.norm(), W.norm()
                    a2, b2 = x/(x+y), y/(x+y)
                    X = a2*(H/x)+b2*(W/y)
                    assert (X - sp.eye(D)/(x+y)).applyfunc(sp.simplify).is_zero_matrix
                total += 1
    source = [0, 1, -1, sp.I, -sp.I, sp.Rational(1, 2), 2, -2, -sp.Rational(1, 2)]
    count = 0
    for dim in range(1, 8):
        for spec in combinations_with_replacement(source, dim):
            pairs = sum(x*y == 1 for i, x in enumerate(spec) for y in spec[:i])
            h = pairs + spec.count(1)
            s = 0
            while s*(s+1) < 2*h:
                s += 1
            assert s <= sum(abs(x) for x in spec)
            count += 1
    print(f"06a  {total} truncated swaps (both cuts), {count} reciprocal spectra")


def singular_cases():
    # Compare the characteristic polynomial under different paddings.
    # The trace-of-powers formula below follows directly by taking even/odd powers
    # of a swapped Kronecker product. Include genuinely defective Jordan matrices.
    z = sp.Symbol('z')
    rng = np.random.default_rng(1802)
    count = 0
    for m in range(1, 5):
        for n in range(1, 5):
            for which in range(4):
                A = sp.Matrix(rng.integers(-2, 3, (m, n)))
                B = sp.Matrix(rng.integers(-2, 3, (n, m)))
                if which == 0:
                    A[0, :] = sp.zeros(1, n)
                if which == 1:
                    B[:, 0] = sp.zeros(n, 1)
                if which == 2 and m == n:
                    A = sp.eye(m)
                    B = sp.Matrix(m, m, lambda i, j: int(i == j or j == i+1))
                D, r = m*n, max(m, n)
                M = sp.Matrix(D, D, lambda i, j: A[i//n, j%n]*B[i%n, j//n])
                L = B*A
                # Use Newton's identities to avoid numerical roots when eigenvalues coincide.
                traces = [0]
                for j in range(1, r**2+1):
                    traces.append((L**j).trace() if j % 2 else (L**(j//2)).trace()**2)
                coeffs = [sp.Integer(1)]
                for j in range(1, r**2+1):
                    coeffs.append(-sum(coeffs[j-k]*traces[k] for k in range(1, j+1))/j)
                assert coeffs == M.charpoly(z).all_coeffs() + [0]*(r*r-D)
                count += 1
    print(f"06b  {count} characteristic polynomials, including singular and Jordan cases")


def rectangle():
    # Compare the explicit estimates to direct Euclidean lengths.
    rng = np.random.default_rng(4007)
    used = 0
    for t, u, a, b in rng.uniform(0.005, 3.99, (24000, 4)):
        S = t*t+u*u
        lo, hi = max(-1, (a*a-S)/(2*t*u)), min(1, (S-b*b)/(2*t*u))
        assert (lo < hi) == (max(a, b) < t+u and a*a+b*b < 2*S)
        if lo < hi:
            c = (lo+hi)/2
            e, f = np.array([1., 0]), np.array([c, sqrt(1-c*c)])
            for g, r in ((f, a), (-f, b)):
                w = t*e+u*g
                k = np.linalg.norm(w)
                assert k > r
                p = w/k*(k-r)/(t+u)
                phi = t*np.linalg.norm(e-p) + u*np.linalg.norm(g-p) + r*np.linalg.norm(p)
                assert 2*(t+u-phi) >= (k-r)**2/(t+u) - 5e-13
            used += 1
        elif max(a, b) < t+u:
            shift = (a*a-b*b)/2
            assert -S < shift < S and sqrt(S+shift) <= a+1e-13 and sqrt(S-shift) <= b+1e-13
    delta = 6/sqrt(5)
    a, b = (2/sqrt(5), 1/sqrt(5))
    p, q = (2/(3*sqrt(5)), 5/(12*sqrt(5)))
    plus = 2*sqrt((a-p)**2+b**2) + 8*p/5
    minus = 2*sqrt((b-q)**2+a**2) + 14*q/25
    bound = 2**(-225*(4-2*plus)/delta)+2**(-225*(4-2*minus)/delta)
    assert abs(bound-2**(1-225*(10*sqrt(5)-22)/15)) < 1e-14 and bound < .048
    print(f"06c  24000 rectangles, {used} admissible placements; F(225) <= {bound:.9f}")


if __name__ == "__main__":
    swap_tests()
    singular_cases()
    rectangle()
