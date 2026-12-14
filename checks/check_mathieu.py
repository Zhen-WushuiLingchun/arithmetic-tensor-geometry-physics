"""Chapter 16. Compare the cosine WKB operator and the transmon's two
boundary conditions. The ground-state enclosures use integer determinants,
including the effect of both infinite charge tails. Decimal asymptotic
ratios and elliptic quadrature are separate numerical checks.
"""
from fractions import Fraction as F
from math import lcm, prod
from functools import cache
import mpmath as mp
import sympy as sp

if not __debug__:
    raise RuntimeError("run without -O")


# Formal WKB computation used in chapter 16.
#
# u = energy in units of E_J, c = cos(theta). Work with
# P^2 + (hbar/i) P' = 2(u+c). Q_j = P_j * p^(3j-1) has a factor sin(theta)
# for odd j. Only the remaining polynomial is stored. Row n multiplies
# (J, dJ/du) at order hbar^(2n), for either choice of the classical cycle.
u, c = sp.symbols("u c")
b = 2*(u+c)
pf = 1/(4*(1-u*u))


@cache
def numerator(n):
    if n == 0:
        return sp.Integer(1)
    q = numerator(n-1)
    if n % 2:
        v = -b*sp.diff(q,c)+(3*n-4)*q
    else:
        v = b*(c*q-(1-c*c)*sp.diff(q,c))+(3*n-4)*(1-c*c)*q
    v += sum(numerator(j)*numerator(n-j)*(1-c*c if j%2 and (n-j)%2 else 1)
             for j in range(1,n))
    return sp.expand(-v/2)


@cache
def derivative(n):
    if not n:
        return sp.Integer(1),sp.Integer(0)
    a,b1 = derivative(n-1)
    return sp.factor(a.diff(u)+pf*b1),sp.factor(a+b1.diff(u))


@cache
def row(n):
    p = sp.Poly(numerator(2*n).subs(c,c/2-u),c)
    if p.degree() > 2*n:
        raise ValueError(n)
    def coord(i):
        return sp.factor(sum((-1)**n*p.nth(j)*derivative(3*n-j)[i] /
                             prod(1-2*k for k in range(3*n-j))
                             for j in range(2*n+1)))
    return coord(0),coord(1)


def formal():
    for i in range(2):
        j = lambda d: derivative(d)[i]
        assert sp.factor(row(1)[i]-(2*u*j(2)+j(1))/48)==0
        assert sp.factor(row(2)[i]-(28*u**2*j(4)+120*u*j(3)+75*j(2))/23040)==0
    e,h,N = sp.symbols("e h N")
    # Expand the components of each contour integrand *before* reduction.
    assert numerator(2) == c**2/8-c*u/2-sp.Rational(5,8)
    assert sp.expand(numerator(4)*128-(-25*c**4+456*c**3*u-560*c**2*u**2+890*c**2+
                                    64*c*u**3-872*c*u+448*u**2-1105))==0
    J = sum(e**(j+1)*sp.binomial(2*j,j)**2/32**j/(j+1) for j in range(9))
    f = []
    for n in range(3):
        a,b = row(n)
        f.append(sp.series(a.subs(u,e-1)*J+b.subs(u,e-1)*J.diff(e),e,0,5-2*n).removeO())
    assert f[1] == sp.Rational(1,64)+5*e/1024+35*e**2/16384
    assert f[2] == sp.Rational(17,131072)
    E = h*N
    for i in (2,3,4):
        eq = sum(h**(2*n)*fn.subs(e,E) for n,fn in enumerate(f))
        E -= sp.factor(sp.expand(eq).coeff(h,i))*h**i
    B = N # N here is the shifted level label
    assert sp.expand(E-(h*B-h**2/16*(B**2+sp.Rational(1,4))-
                  h**3/256*(B**3+3*B/4)-h**4/4096*
                  (5*B**4/2+17*B**2/4+sp.Rational(9,32)))) == 0
    d = sp.expand(E.diff(B)/h)
    exponent = sp.integrate(sp.cancel(8*(d-1+h*B/8)/h**2),h)
    fluct = sp.series(d*sp.exp(exponent),h,0,3).removeO().expand()
    assert sp.expand(fluct-1+h/32*(3*B*B+4*B+sp.Rational(3,4))-
      h**2/32768*(144*B**4+64*B**3-312*B**2-176*B-87)) == 0
    assert fluct.subs(B,sp.Rational(1,2))==1-7*h/64-59*h**2/8192
    print("Riccati through P4, common period operator, bottom inversion, fluctuation factor OK.")


def pd(r,g2,cut,value,wall):
    # Positivity of a tridiagonal matrix, via integer leading minors.
    scale = lcm(2,value.denominator,r,wall.denominator)
    a,b = 0,1
    for j in range(-cut,cut+1):
        d = scale+(scale//r)*(2*j-g2)**2-(scale//value.denominator)*value.numerator
        if abs(j) == cut:
            d -= (scale//wall.denominator)*wall.numerator
        a,b = b,d*b-(scale//2)**2*a
        if b<=0:
            return False
    return True


def energy_interval(r,g2,cut=28,bits=122):
    # At test energy lambda <= 2, tail d>=1+(2*cut+1)^2/r loses
    # at most 1 to hopping. Each crossing has strength 1/2.
    gap = F((2*cut+1)**2,r)-2
    if gap <= 0 or g2 not in (0,1):
        raise ValueError((r,g2,cut))
    def bracket(wall):
        l,h=F(0),F(2)
        assert pd(r,g2,cut,l,wall) and not pd(r,g2,cut,h,wall)
        for _ in range(bits):
            m = (l+h)/2
            if pd(r,g2,cut,m,wall):
                l = m
            else:
                h = m
        return l,h
    return bracket(1/(4*gap))[0],bracket(F(0))[1]


def width(r,cut=28):
    l0,h0 = energy_interval(r,0,cut)
    l1,h1 = energy_interval(r,1,cut)
    return l1-h0,h1-l0


def dec(x):
    return mp.mpf(x.numerator)/x.denominator


def table():
    mp.mp.dps=54
    for R in (8,18,32,50,72,98,128,200):
        a,b = width(R)
        assert a>0 and b-a<F(1,10**31),(R,a,b,b-a)
        low,high = dec(a),dec(b)
        assert mp.nstr(low,12)==mp.nstr(high,12)
        h = mp.sqrt(mp.mpf(8)/R)
        lead = 16*mp.sqrt(h/mp.pi)*mp.exp(-8/h)
        print(R,mp.nstr(h,6),mp.nstr(low,12),mp.nstr(high-low,3),
              mp.nstr(low/lead,11),mp.nstr(1-7*h/64,10),mp.nstr(1-7*h/64-59*h*h/8192,10))


def classical():
    mp.mp.dps=50
    for m in [mp.mpf(1)/3,mp.mpf(1)/2,mp.mpf(7)/8]:
        def action(mx):
            return 16*(mp.ellipe(mx)-(1-mx)*mp.ellipk(mx))
        theta=2*mp.asin(mp.sqrt(m))
        A = 4*mp.quad(lambda x:2*mp.sqrt(abs(m-mp.sin(x/2)**2)),[0,theta])
        B = 4*mp.quad(lambda x:2*mp.sqrt(abs(m-mp.sin(x/2)**2)),[theta,mp.pi])
        a,b = 4*mp.ellipk(m),-4*mp.ellipk(1-m)
        assert max(abs(A-action(m)),abs(B-action(1-m)),abs(A*b-a*B+32*mp.pi))<mp.mpf('1e-43')
        for mx in (m,1-m):
            assert abs(mp.diff(action,mx,2)/4-action(mx)/(16*mx*(1-mx)))<mp.mpf('1e-42')
        print("m, J_A, J_B, T_A, T_B",*(mp.nstr(v,13) for v in (m,A,B,a,-b)))


def diagrams():
    # Escobar-Ruiz, Shuryak and Turbiner, arXiv:1505.05115v3,
    # Eq. (8), Eq. (12) and Table I with symmetry factors.
    decimals = [76497376,12018080,21795546,126625453,89343699,136767200,
                95677222,316847853,308988525,61784864,-53695603,-347282176,
                -71612992,-183024909,-114906259,-111263501]
    numeric = F(sum(decimals),10**9)
    assert numeric == F(364560378,10**9)
    rational = (-F(189199,756000)-F(73931,47250)+F(184,315)-F(379,630)
                -F(244,945)+F(16,45)+F(341,1152))
    assert rational == -F(124333,86400)
    assert -F(59,128)-rational == F(21127,21600)
    irr = (467*mp.zeta(2)-204*mp.zeta(3)+27*mp.zeta(4))/900
    total = dec(numeric+rational)+irr
    assert abs(total+mp.mpf(59)/128)<mp.mpf("2.1e-9")
    print("Sum from the decimal table:",mp.nstr(total,19),"; implied remainder:",
          mp.nstr(-mp.mpf(59)/128-dec(rational)-irr,19))


def sample():
    z = 10**20
    for g,v in enumerate([19486440906866425448,19486442030631681433]):
        assert pd(50,g,16,F(v,z),F(25,1978))
        assert not pd(50,g,16,F(v+1,z),F(0))
    print("The 33-by-33 integer example matches the larger enclosure.")


if __name__ == '__main__':
    formal()
    classical()
    table()
    diagrams()
    sample()
