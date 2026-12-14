"""Separate tests for the unreviewed Mathieu note. No TBA iteration is used
for the moment comparison. The two half-line solutions are integrated from
large t, then compared to the formal Riccati coefficients. These floating-
point tests do not certify the continuum moment representation.
"""
from itertools import combinations
import sys
import numpy as np
import sympy as sp
from scipy import integrate, special
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_mathieu import row,u

if not __debug__:
    raise RuntimeError("run without -O")


def exact(last):
    rows = [row(n) for n in range(last+1)]
    for n,(a,b) in enumerate(rows):
        assert sp.cancel(a.subs(u,-u)-(-1)**n*a)==0
        assert sp.cancel(b.subs(u,-u)+(-1)**n*b)==0
    # Determinant of actions (not of coefficient rows) includes -32 pi.
    count = 0
    for i,j in combinations(range(last+1),2):
        e = sp.factor(sp.Matrix([rows[i],rows[j]]).det())
        a,b = map(lambda t: sp.Poly(t,u),sp.fraction(e))
        for z in (-1,1):
            while b.eval(z)==0:
                b = b.exquo(sp.Poly(u-z,u))
        assert not b.count_roots(-1,1)
        paired = i%2 == j%2
        if paired:
            assert a.eval(0)==0
            a = a.exquo(sp.Poly(u,u))
        assert not a.count_roots(-1,1),(i,j,e)
        for side in (-1,1):
            predicted = (-1)**(j+1)*side if paired else (-1)**j
            assert -sp.sign(e.subs(u,sp.Rational(side,2))) == predicted
        count += 1
    print("Exact signs and zeros for",count,"pairs with 0 <= r < s <=",last,flush=True)


def Q(k,mu):
    """Wronskian/2 = -psi(0) psi'(0), psi=e^-t sqrt(2/t) w(t).
    Real part of k nonnegative. Continue from positive real t to arg(k)."""
    T = max(42.,8*abs(k)**2+36)
    coeff = [1.+0j]
    for j in range(34):
        extra = 16*k**4*coeff[j-2] if j>=2 else 0
        coeff.append(((8*mu*k*k-.25-j*(j+1))*coeff[-1]+extra)/(2*(j+1)))
    w = sum(c/T**j for j,c in enumerate(coeff))
    v = sum(-j*c/T**(j+1) for j,c in enumerate(coeff))
    t = 2*k
    def run(z0,z1,state,fun):
        if z0==z1:
            return state
        dz = z1-z0
        sol = integrate.solve_ivp(lambda s,y: dz*np.array(fun(z0+dz*s,y)),
                                   (0,1),state,method="DOP853",rtol=2.e-11,atol=1.e-13)
        assert sol.success
        return sol.y[:,-1]
    def scaled(z,y):
        a,b = y
        return b, 2*b+((8*mu*k*k-.25)/z**2+16*k**4/z**4)*a
    mid = max(1.,abs(t))
    w,v = run(T,mid,(w,v),scaled)
    if t==mid:
        return float(np.exp(-2*t)*(w*((1+1/(2*t))*w-v)).real)
    psi = np.sqrt(2/mid)*np.exp(-mid)*w
    dr = np.sqrt(2/mid)*np.exp(-mid)*((mid+.5)*w-mid*v)
    def rlog(r,y):
        return y[1],(np.exp(-2*r)+8*mu*k*k+16*k**4*np.exp(2*r))*y[0]
    f,b = run(-np.log(mid),-np.log(t),(psi,dr),rlog)
    if np.isreal(k):
        return float((f*b/2).real)
    return f*b/2


def periods(mu):
    m = .5*(1+mu)
    A = 16*(special.ellipe(m)-(1-m)*special.ellipk(m))
    B = 16*(special.ellipe(1-m)-m*special.ellipk(1-m))
    return np.array([[A,B],[4*special.ellipk(m),-4*special.ellipk(1-m)]])


def check_inverse():
    # The printed example uses unrounded data, then separately quantifies
    # the loss of accuracy if one has only the eight displayed decimals.
    u0 = sp.Rational(3, 5)
    forward = sp.Matrix([row(i) for i in (1, 2)]).subs(u, u0)
    backward = sp.Matrix([[-281088, 3145728], [809760, -1474560]]) / 14125
    assert forward * backward == sp.eye(2)
    gain = max(sum(abs(v) for v in r) for r in backward.tolist())
    assert gain == sp.Rational(281088 + 3145728, 14125)
    classic = periods(float(u0))
    observed = np.array([[.30170183, -.11309319], [.07919242, .00148546]])
    assert np.max(abs(np.array(forward, float) @ classic - observed)) <= 5e-9
    recovered = np.array(backward, float) @ observed
    assert np.max(abs(recovered - classic)) <= 5e-9 * float(gain)
    assert np.max(abs(classic - [[11.63278174, 2.58137887], [9.02882131, -6.63849439]])) <= 5e-9
    print(f"Two-row inverse at u=3/5, max absolute error factor {float(gain):.5f}")


def check_moments():
    mu = .6
    for k in (.04,.16,.75,1.3,2.1):
        imag = abs(Q(k*1j,mu))**2
        real = 1+Q(k,-mu)**2
        assert abs(imag-real) < 1.e-8*real
    print("QQ checked at five imaginary arguments against reflected energies",flush=True)
    z,w = np.polynomial.legendre.leggauss(24)
    pairs = [(z0*(b-a)/2+(b+a)/2,w0*(b-a)/2)
             for a,b in zip([-40,-14,-7,-3,-1,1],[-14,-7,-3,-1,1,3])
             for z0,w0 in zip(z,w)]
    x = np.exp([t for t,_ in pairs])
    weights = np.array([a for _,a in pairs])*x
    P = periods(mu)
    # Values above k=10 are exponentially small at this energy.
    W = np.array([[Q(k,s*mu) for k in x] for s in [1,-1]])
    assert (W>0).all()
    assert (np.diff(W,axis=1)<0).all()
    # The relative separation at k=exp(-40) is below double precision.
    # Keep the full quadrature grid, only test strict ordering where resolved.
    resolved = x > np.exp(-11)
    assert (W[0,resolved]>W[1,resolved]).all()
    L = np.log1p(W**2)
    assert (np.diff((L[0]/L[1])[resolved])>0).all()
    for n in range(1,5):
        direct = np.array([float(f.subs(u,sp.Rational(3,5))) for f in row(n)])@P
        integral = (2/np.pi)*(L@(weights*x**(2*n-2)))*np.array([1,(-1)**n])
        err = max(abs(integral/direct-1))
        assert err < 2.e-8,(n,direct,integral,err)
        print(f"order {2*n}, {direct}, max rel. err. {err:.3g}",flush=True)
    for k in (.08,.4,2):
        y = np.log([Q(k,mu),Q(k,-mu)])
        target = -.5*k*P[0,::-1]+(k/np.pi)*(L[::-1]@(weights/(k*k+x*x)))
        assert max(abs(y-target)) < 4.e-9,(y,target)
    print("Three independent checks of half-plane integral and cycle signs.")


if __name__ == "__main__":
    exact(int(sys.argv[1]) if len(sys.argv)>1 else 7)
    check_inverse()
    check_moments()
