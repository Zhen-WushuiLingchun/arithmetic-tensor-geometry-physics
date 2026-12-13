"""Chapter 15. Verify the logarithmic flux, the single-site normalization and
the identification of both solutions of the Franel recurrence. Numerical
quadrature in this file provides checks only. check_sunrise.py uses the real
two-dimensional integral and a separate continuation through the upper lip.
"""
from fractions import Fraction
from math import comb, pi

import mpmath as mp
import numpy as np
import sympy as sp

if not __debug__:
    raise RuntimeError("run without -O")


def torsion():
    for d in (2, 3, 4, 7, 20):
        z = np.diag(np.exp(2j*pi*np.arange(d)/d))
        x = np.roll(np.eye(d), 1, axis=0)
        good = [k for k in range(d) if 2*k % d == 0]
        assert np.flatnonzero(abs(np.diag(z@z)-1)<1.e-12).tolist() == good
        assert len(good) == 1 + (d % 2 == 0)
        if d % 2 == 0:
            xh = np.linalg.matrix_power(x, d//2)
            assert np.allclose(z@xh, -xh@z, rtol=0, atol=1.e-13)
            assert np.array_equal(xh[:,0], np.eye(d)[:,d//2])
    print('One-cell constraints checked for d=2,3,4,7,20.')


def divergence():
    x,y,h = sp.symbols('x y h')
    p = 2+x+1/x+y+1/y+x/y+y/x

    def diff(f):
        return sp.Matrix([x*f.diff(x),y*f.diff(y)])

    def div(v):
        return diff(v[0])[0]+diff(v[1])[1]

    M = sp.Matrix([[1,sp.Rational(1,2)],[sp.Rational(1,2),1]])
    q = x*x/y+y*y/x+x/y**2+y/x**2+x*y+1/(x*y)
    c = -2*(p-2)-sp.Rational(2,3)*q
    V = M*diff(p)
    A = M*diff(c)
    H = h*(h+1)*(h-8)
    b = lambda t:t/(1+t)**2
    C = (x*x+x*(1+y)**2+y*y)
    F = 1/(p-h)
    for residual in (p-(1+x)*(1+1/y)*(1+y/x),
                     V[0]-(x-1)*(2*x*y+x+y*y+2*y)/(2*x*y),
                     A[0]+(x-1)*(x+1)*C/(x**2*y),
                     div(V)-(p-2),div(A)-2*(V.dot(diff(p))-p**2+6*p+4),
                     div(A)*p-2*A.dot(diff(p))+2*p**2+8*p,
                     (H*F.diff(h)).diff(h)+(h-2)*F-div((A-h*V)*F**2),
                     A[0]/p**2+(x-1)/(x+1)*(b(y)+b(x/y)-2*b(y)*b(x/y))):
        assert sp.factor(residual) == 0
    print('Logarithmic divergence and all three polynomial coefficients, side flux OK.')


def sector(L,h):
    x = mp.exp(L)
    def flux(v):
        y = mp.exp(v)
        p = (1+x)*(1+y)*(x+y)/(x*y)
        V = (x-1)*(2*x*y+x+y*y+2*y)/(2*x*y)
        A = -(x-1)*(x+1)*(x*x+x*(1+y)**2+y*y)/(x*x*y)
        return (A-h*V)/(p-h)**2
    return mp.quad(flux, [0,L/2,L])


def lattice():
    # Average the (A,A) entry of the 2x2 inverse, not its trace.
    n = 192
    e = np.exp(2j*pi*np.arange(n)/n)
    f = 1+e[:,None]+e[None,:]
    X = np.abs(f)**2
    for w in [mp.mpf('3.1'),mp.mpf(4),mp.mpf(20)]:
        D2 = (w-1)**3*(w+3)
        m = 1-16*w/D2
        R = 2*mp.ellipk(1-m)/(mp.pi*mp.sqrt(D2))
        G = np.mean(float(w)/(float(w)**2-X))
        agm = 1/mp.agm(mp.sqrt((w-3)*(w+1)**3),mp.sqrt(D2))
        assert abs(R-agm) < mp.mpf('1.e-40')
        assert abs(G-float(w*R)) < 4.e-14
        # Kogan-Gumbs (14), (21) and (36), E_triangle=w²-3, k²=1-m.
        # Here mpmath.ellipk uses the parameter k².
        quoted21 = mp.ellipk(1-m)/(mp.pi*mp.sqrt(D2))
        triangle14 = np.mean(1/(float(w)**2-3-(X-3)))
        assert abs(triangle14-float(2*quoted21)) < 4.e-14
        assert abs(2*G-float(2*w*triangle14)) < 1.e-14
        assert abs(triangle14/float(quoted21)-2) < 5.e-13
        assert abs(np.mean(-1/(float(w)**2-X)**2)-
                   float(mp.diff(lambda s: 1/mp.agm(mp.sqrt((mp.sqrt(s)-3)*(mp.sqrt(s)+1)**3),
                                  mp.sqrt((mp.sqrt(s)-1)**3*(mp.sqrt(s)+3))),w*w)))<4.e-14
        print('w',mp.nstr(w,7),'G_A',mp.nstr(w*R,18),'D R',mp.nstr(mp.sqrt(D2)*R,18))
    # Check explicitly that the shifted moments are binomial cubes.
    for r in range(12):
        assert abs(np.mean((X-1)**r)-franel(r)) < 1.e-14 * franel(r)


def franel(n):
    return sum(comb(n,k)**3 for k in range(n+1))


def apery():
    mp.mp.dps = 120
    F, G = [1,2], [Fraction(0),Fraction(1)]
    for n in range(1,91):
        F.append(franel(n+1))
        q = 7*n*(n+1)+2
        assert (n+1)**2*F[-1] == q*F[n]+8*n*n*F[n-1]
        G.append((q*G[n]+8*n*n*G[n-1])/(n+1)**2)
        assert F[n]*G[n+1] - F[n+1]*G[n] == Fraction((-8)**n, (n+1)**2)
        assert F[n]*((n+1)**3) >= 8**n
        E = mp.pi**2/24-mp.mpf(G[n].numerator)/(G[n].denominator*F[n])
        assert 0 < (-1)**n * E < mp.pi**2/(24*F[n])
        if n in (1,2,3,4,5,10,20,90):
            print(f'n={n}, F={F[n]}, G/F error (target-approx)',mp.nstr(E,13))


if __name__ == "__main__":
    torsion()
    divergence()
    mp.mp.dps = 45
    for L in (8,16,32):
        for h in (mp.mpf(-3),mp.mpf(0),mp.mpf(7)):
            result = sector(L,h)
            assert abs(result+1) < 100*L*mp.exp(-L)
            if h == 7:
                print('L',L,'outer flux for h=7',mp.nstr(result,18))
    lattice()
    apery()
