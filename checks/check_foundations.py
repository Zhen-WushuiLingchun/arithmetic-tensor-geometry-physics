"""Reproduce arithmetic tables and test the reductions by independent finite computations.
The high-precision, symbolic, and sampling checks have different evidential strength.
Run without Python's -O. No downloaded data and no writes to the source repository.
"""
from collections import Counter
from itertools import combinations, product
from math import ceil, gcd, log, sqrt
from pathlib import Path
import mpmath as mp
import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
rng = np.random.default_rng(20261214)


def strassen():
    # Noncommuting blocks. Check against ordinary multiplication, not the scalar expansion.
    for n in (1, 2, 3, 7):
        for _ in range(25):
            a, b, c, d, e, f, g, h = rng.integers(-9, 10, (8, n, n))
            m = [(a+d)@(e+h), (c+d)@e, a@(f-h), d@(g-e), (a+b)@h, (c-a)@(e+f), (b-d)@(g+h)]
            i, j, k, l, o, p, q = m
            C = np.block([[i+l-o+q, k+o], [j+l, i-j+k+p]])
            assert np.array_equal(C, np.block([[a, b], [c, d]]) @ np.block([[e, f], [g, h]]))
    print("01   Strassen: 100 exact products, block sizes 1,2,3,7")


def geometric():
    c = (2*sqrt(2)-1-sqrt(3))/2
    assert ceil(5/c) == 104 and 0.235 < 2**(1-64*c) < 0.236
    for rho in np.linspace(0, sqrt(2), 201):
        t = 1 - rho/sqrt(4-rho*rho)
        cost = lambda s: 2*np.sqrt(1+(1-s)**2)+rho*s
        assert abs(cost(t)-rho-sqrt(4-rho*rho)) < 1e-13
        assert cost(t) <= min(cost(np.linspace(0, 1, 2001))) + 1e-12
    print(f"02   Relay upper certificate: exponent {c:.9f}, F(64) <= {2**(1-64*c):.9f}")


def branches():
    def draw(m, n):
        z = rng.normal(size=(m, n)) + 1j*rng.normal(size=(m, n))
        return z/np.linalg.norm(z)

    err, blocks, experiments = 0, 0, 0
    for m, n in product(range(1, 6), repeat=2):
        I, J = np.eye(m), np.eye(n)
        D, k = m*n, min(2, m)*min(2, n)
        Y = np.einsum("ac,bd->abdc", I, J).reshape(-1, m)
        for repetition in range(22):
            A, B = draw(m, n), draw(m, n)
            if repetition == 0:  # exact coincidence of principal directions
                A, B = np.zeros((m, n)), np.zeros((m, n))
                A[0, 0] = B[0, 0] = 1
            if repetition == 1:
                A = B
            if repetition == 2 and min(m, n) >= 2:
                A = np.zeros((m, n))
                B = A.copy()
                A[0, 0] = A[1, 1] = B[0, 1] = 1/sqrt(2)
                B[1, 0] = -1/sqrt(2)
            U = np.einsum("ab,dj->abdj", A, J).reshape(-1, n)
            V = np.einsum("ad,bj->abdj", B, J).reshape(-1, n)
            basis = np.c_[U, V]
            fitted = basis @ np.linalg.lstsq(basis, Y, rcond=1e-12)[0]
            actual = np.linalg.norm(fitted)**2
            if repetition == 2 and min(m, n) >= 2:
                assert abs(actual-4) < 1e-11
            L, s, RH = np.linalg.svd(A.conj().T @ B)
            x, y = A @ RH.T, B @ L.conj()
            t = np.linalg.norm(x-y, axis=0)**2
            assert max(t-4*(1-s)) < 1e-10
            f = np.linalg.norm(x+y, axis=0)**2 / (2*(1+s))
            f += np.divide(t, 2*(1-s), out=np.zeros_like(t), where=s<1-1e-12)
            assert max(f-np.linalg.norm(x, axis=0)**2-np.linalg.norm(y, axis=0)**2-2*s) < 1e-10
            err = max(err, abs(sum(f)-actual))
            assert actual <= k + 1e-10 and sum(s) <= 1 + 1e-10
            blocks += len(s)
        Y = Y.reshape(m, n, n, m).transpose(0, 1, 3, 2) / sqrt(D)
        u, v = np.zeros_like(Y), np.zeros_like(Y)
        if k == 4:
            u[:2, :2, :2, :2] = np.einsum("ab,cd->abcd", np.eye(2), np.eye(2))/2
            alt = np.array([[0, 1], [-1, 0]])
            v[:2, :2, :2, :2] = np.einsum("ad,cb->abcd", alt, alt)/2
        else:
            u[0, 0, 0, 0] = v[min(m-1, 1), min(n-1, 1), min(m-1, 1), min(n-1, 1)] = 1
        for p in [1e-5, *np.arange(1, 101)/100]:
            # Rationalize the small root to avoid subtractive cancellation.
            w = k*p if k*p <= 1 else k*(1-p)/(k-1)
            r = w/(2*(1+sqrt(max(0., 1-w))))
            out = sqrt(r*(1-r))*(u+v) if k*p <= 1 else r*u+(1-r)*v
            prob = np.vdot(out, out)
            F = abs(np.vdot(out, Y))**2/prob
            assert abs(p-prob) < 1e-12 and abs(F-min(k, 1/p)/D) < 1e-12
            experiments += 1
    assert err < 1e-10
    print(f"03   Two paths: {blocks} principal blocks vs least squares, max diff {err:.2g}; "
          f"{experiments} attained points")


def places():
    # Recover p-adic elementary divisors from gcds of minors, then use a real SVD.
    count, smallest = 0, float("inf")
    for l, d in ((2, 1), (.35, .4), (3., 2.)):
        alpha, w = l/(2*d+l), d+l/2
        for X in [np.array([[1,1],[1,-1]]), np.eye(3, dtype=int),
                  np.array([[2,4],[4,8],[6,12]]), *rng.integers(-8, 9, (16, 3, 4))]:
            M = sp.Matrix(X)
            r = M.rank()
            gcds = [1]
            for j in range(1, r+1):
                rows, cols = X.shape
                minors = [abs(int(M.extract(a, b).det())) for a in combinations(range(rows), j)
                          for b in combinations(range(cols), j)]
                gcds.append(gcd(*minors))
            factors = [sp.factorint(b//a) for a, b in zip(gcds, gcds[1:])]
            primes = set().union(*factors)
            q = np.linalg.svd(X, compute_uv=False)[:r]**2
            probs = q/q.sum()
            entropy = log(sum(probs**alpha))/(1-alpha)
            P = w*log(sum(q**alpha))
            assert abs(P-l*log(np.linalg.norm(X))-d*entropy) < 2e-11
            loss = d*sum(log(r/sum(p**(-l*fac.get(p, 0)/d) for fac in factors)) for p in primes)
            gap = P-(d+l/2)*log(r)-loss
            smallest = min(smallest, gap)
            assert gap > -1e-10
            count += 1
    tests = 0
    for m in range(1, 8):
        mod = 2**m
        for j, h in product(range(m+2), range(1, m+1)):
            out = [Counter() for _ in range(2**h)]
            for u, v in product(range(mod), repeat=2):
                out[u >> (m-h)][((u+(v << j)) % mod) >> (m-h)] += 1
            for c in out:
                assert len(c) == 2**min(h, max(0, m-j)) and len(set(c.values())) == 1
                tests += 1
    print(f"04   Local prices: {count} matrix/scale tests, minimum gap {smallest:.2g}; "
          f"{tests} exact conditional distributions")


def periods():
    mp.mp.dps = 60
    for m in map(mp.mpf, (".07", "0.33333333333333333333333333333333", ".90")):
        k, e = mp.ellipk(m), mp.ellipe(m)
        c, h = mp.ellipk(1-m), mp.ellipe(1-m)
        kp, kpp = mp.diff(mp.ellipk, m), mp.diff(mp.ellipk, m, 2)
        assert abs(k*h+e*c-k*c-mp.pi/2) < mp.mpf("1e-50")
        assert abs(m*(1-m)*kpp+(1-2*m)*kp-k/4) < mp.mpf("1e-50")
        # Endpoint-singular second path, independently of the trig substitution.
        q = lambda x: 1/mp.sqrt(x*(x-1)*(1-m*x))
        with mp.workdps(90):
            assert abs(mp.quad(q, [1, 1/m]) - 2*c) < mp.mpf("1e-38")
            assert abs(mp.quad(lambda x: (1-m*x)*q(x), [1, 1/m]) - 2*(c-h)) < mp.mpf("1e-38")
    print("05a  Legendre relation, differential equation and second path at 3 parameters")
    # The integer comparison certifies first visits. No trigonometry enters this loop.
    expected = [7, 27, 61, 61, 393, 2690, 2690, 13843, 58062, 102281]
    a, b, c, scale, hits = 1, 0, 1, 10, []
    src = (ROOT/"chapters/guide/approximation.tex").read_text(encoding="utf-8")
    for q in range(1, expected[-1]+1):
        a, b, c = 3*a-4*b, 4*a+3*b, 5*c
        while scale*(c-a) <= 2*c:
            hits.append(q)
            assert f"{len(hits)}&{q}&" in src
            error = mp.mpf(c-a)/(2*c)
            trig = mp.sin(q*mp.atan2(4, 3)/2)**2
            assert abs(error-trig) < mp.mpf("1e-49")
            scale *= 10
    assert hits == expected
    print("05b  Exact first returns at 10^(-k):", hits)


if __name__ == "__main__":
    strassen()
    geometric()
    branches()
    places()
    periods()
