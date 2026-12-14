"""Independent tests of the geometric and differential parts of the note.
Numerical continuation does not verify the arithmetic orbit theorem.
"""
from fractions import Fraction as Q

import mpmath as mp
import sympy as sp
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_sunrise import start, continue_to, polynomial

if not __debug__:
    raise RuntimeError("run without -O")


def j(t):
    return (t-3)**3*(t**3-9*t*t+3*t-3)**3/((t-9)*(t-1)**3*t**2)


def geometry():
    t, z, x, y = sp.symbols('t z x y')
    a = (t**2-6*t-3)/4
    b = t
    c4 = 16*(a*a-3*b)
    delta = 16*b*b*(a*a-4*b)
    assert sp.factor(delta-t*t*(t-1)**3*(t-9)) == 0
    assert sp.factor(c4**3/delta - j(t)) == 0
    assert sp.factor(z**6*j(1/z)).subs(z, 0) == 1
    # Direct pullback to the affine cubic of Bloch--Vanhove, (4.4).
    F = (x+y+1)*(x+y+x*y)-t*x*y
    u = (x+y+1-t)/(x+y)
    v = (t-1)*(x-y)*(x+y+1-t)/(2*(x+y)**2)
    assert sp.factor((v*v-u*(u**2+a*u+b))/F + (t-1)**2*(x+y+1-t)/(x+y)**4) == 0
    # The hexagon on the blow-up: two coordinate factors may vanish.
    r, s = sp.symbols('r s')
    G = sp.cancel(F.subs({x:r, y:r*s})/r)
    assert G.subs(r, 0) == 1+s and G.subs(s, 0) == 1+r
    assert G.subs({r:0, s:0}) == 1
    assert j(Q(16)).denominator % 7 == 0
    for p in [11, 179, 2879, 46073]:
        assert sp.isprime(p)
        assert j(16+Q(1, p)).denominator % p**6 == 0
    print("Weierstrass substitution, discriminant, blow-up and denominator tests OK.")


def indicial():
    z = sp.Symbol("z")
    F = sp.Function("F")(z)
    d = lambda g: sp.diff(g,z)*(-z**2)
    T = lambda g: z*sp.diff(g,z)
    O = lambda g: (T(T(g))-z*(10*T(T(g))+10*T(g)+3*g)
                   +9*z**2*(T(T(g))+2*T(g)+g))
    assert sp.factor(d(polynomial(1/z)*d(z*F))+(1/z-3)*z*F-O(F)) == 0
    ell, a, b = sp.symbols('ell a b')
    # Columns correspond to f, h and the inhomogeneous solution.
    U = sp.Matrix([[1, ell, b*ell-3*ell**2], [0, 1, -6*ell], [0, 0, 1]])
    N = U-sp.eye(3)
    assert N**3 == sp.zeros(3) and (N**2)[0,2] == -6*ell**2
    assert sp.expand((N[:2,2].row_join((N**2)[:2,2])).det()) == -36*ell**3
    assert (N**2).subs(ell, 0) == sp.zeros(3)
    # A nontrivial translation is obtained by using a lift of the scalar 2.
    C = sp.Matrix([[2,0,a],[0,2,b],[0,0,1]])
    U = sp.Matrix([[1,1,0],[0,1,1],[0,0,1]])
    comm = C*U*C.inv()*U.inv()
    assert comm[:2,:2] == sp.eye(2) and comm[1,2] == 1
    print("Indicial operator, Jordan block, two increments and scalar commutator OK.")


def turn(state, center, n=40, direction=-1):
    x = state[0]
    path = [center+(x-center)*mp.exp(direction*2j*mp.pi*i/n) for i in range(1,n)]
    return continue_to(state, path + [x])


def monodromy():
    x = mp.mpf(32)
    def differences(state, center):
        vals = [state]
        for _ in range(3):
            vals.append(turn(vals[-1], center))
        d, dd, ddd = [], [], []
        for j in [1,2]:
            a,b,c,e = (v[j] for v in vals)
            d.append(b-a)
            dd.append(c-2*b+a)
            ddd.append(e-3*c+3*b-a)
        return d,dd,ddd
    S = continue_to(start(), [1+7j, x+12j, x])
    d, dd, ddd = differences(S, 0)
    assert max(map(abs,ddd)) < mp.mpf('1.e-33')
    W = polynomial(x)*(d[0]*dd[1]-d[1]*dd[0])/(2j*mp.pi)**3
    assert abs(W-36) < mp.mpf('1.e-33')
    print("Infinity: P det(Delta,Delta^2)/(2pi i)^3 =",mp.nstr(W,12))
    # At a different cusp the same shortcut fails. The single logarithm
    # at threshold is nonzero, but a second turn difference vanishes.
    S = continue_to(start(), [1+4j, 9+4j, mp.mpf(10)])
    e,ee,eee = differences(S, 9)
    assert abs(e[0])>1 and max(map(abs,ee)) < mp.mpf('1.e-32')
    print("Threshold: |Delta| =",mp.nstr(abs(e[0]),9),
          " |Delta^2| <",mp.nstr(max(map(abs,ee))+mp.mpf('1e-33'),3))


if __name__ == "__main__":
    mp.mp.dps = 48
    geometry()
    indicial()
    monodromy()
