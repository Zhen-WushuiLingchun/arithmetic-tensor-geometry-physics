"""Low energy scalar amplitudes, power equations and localization constraints.

The Cauchy checks use the gamma functions, not the log-series recursion.
The finite grid and interval samples only test normalization. The four-point
CFT inputs and arithmetic independence are not tested by this script.
"""
from mpmath import mp
import sympy as s

if not __debug__:
    raise RuntimeError('do not run optimized')

mp.dps = 82


def taylor(f, indices):
    # Integrate on |s|=0.24, far from the poles (|s|=0.5 in the disk example).
    count = 256
    grid = [mp.mpf('0.24') * mp.expjpi(2*mp.mpf(j)/count) for j in range(count)]
    data = [f(x) for x in grid]
    return [mp.re(mp.fsum(a/x**k for a, x in zip(data, grid))/count) for k in indices]


def same(a, b):
    assert abs(a-b) < mp.mpf('1e-58')*max(1, abs(b)), (a, b)


def gamma():
    z3, z5, z7, z9 = map(mp.zeta, (3, 5, 7, 9))

    def closed(x, c):
        t, u = -x*(1-c)/2, -x*(1+c)/2
        return mp.fprod(mp.gamma(1-v)/mp.gamma(1+v) for v in (x, t, u))

    def opened(x):
        return mp.gamma(1-2*x)*mp.gamma(1+x)/mp.gamma(1-x)

    same(taylor(opened, (6,))[0], 2*z3**2+61*mp.pi**6/1890)
    same(taylor(lambda x: closed(2*x, 0), (6,))[0], 8*z3**2)
    for x in map(mp.mpf, ('0.03', '-0.17', '0.18')):
        same(opened(x), (1-x)*mp.quad(lambda v: v*((v*v/2)**(-2*x)*(1-v*v/2)**x
                      +(1-v*v/2)**(-2*x)*(v*v/2)**x), [0, 1]))
        same(opened(x)/opened(-x), closed(2*x, 0))
    A, B = 4*z3*z9+4*z5*z7, (4*z3*z9+2*z3**4)/3
    data = []
    for c in (mp.zero, mp.mpf('0.5'), mp.mpf('0.91'), -mp.mpf('0.5')):
        U, V = (3+c*c)/4, (1-c*c)/4
        a, b = taylor(lambda x: closed(x, c), (10, 12))
        same(a, (4*z3*z7+2*z5*z5)*U**2*V**2)
        same(b, A*U**3*V**2+B*V**4)
        data.append(b/V)
    P, Q = data[:2]
    same((65536*Q-108*256*P)/3675, A)
    same(64*P-27*A/4, B)
    print('Gamma and disk checks, A B P Q', *(mp.nstr(v, 13) for v in (A, B, P, Q)))


def exact():
    Z, y = s.symbols('Z y', positive=True)
    z2, z4, z6 = (s.zeta(i) for i in (2, 4, 6))
    z222 = s.expand((z2**3-3*z2*z4+2*z6)/6)
    assert z222 == s.pi**6/5040
    z33 = (Z**2-z6)/2
    assert s.expand(s.Rational(520,3)*z222+4*z33-2*Z**2-61*s.pi**6/1890)==0
    assert s.expand(s.Rational(128,3)*z222+16*z33-8*Z**2)==0
    f = 2*Z**2*y**3/3+4*z2*Z*y/3+4*z4/y+4*z6/(27*y**3)
    rhs = -(2*Z*y**s.Rational(3,2)+4*z2/s.sqrt(y))**2
    assert s.expand(y**2*s.diff(f, y, 2)-12*f-rhs)==0
    assert s.expand(y**2*s.diff(y**-3*s.log(y), y, 2)-12*y**-3*s.log(y)+7/y**3)==0
    # Use L^4/l^4 = 4 pi g sqrt(4C+1). Keep 4 in the third Mellin variable.
    L, ell, g, a, b, d = s.symbols('L ell g a b d', positive=True)
    A, B, C, F = s.symbols('A B C F')
    central = ((L**4/(4*s.pi*g*ell**4))**2-1)/4
    S, T = L**2*a/(2*d), L**2*b/(2*d)
    J = 4-S-T
    u = -a-b
    poly = A + B*(S*S+T*T+J*J) + C*S*T*J
    residue = s.residue(s.exp(d)*poly/d**6, d, 0)
    scalar = s.limit(L**14*central**(-s.Rational(5,2))*residue, L, s.oo)
    lhs = a*b*u*scalar/(2**11*s.pi**2*g**2*ell**8)
    rhs = 3*(a*b*u)**2/2**12*g**3*ell**12*F
    H = 945*F/(64*s.pi**3)
    assert s.factor(lhs.subs(C,H)-rhs)==0
    mat = s.Matrix([[7,16,32], [112,272,512]])
    assert mat.rank()==2 and mat*s.Matrix([-32,0,7])==s.zeros(2,1)
    P = mat.col_join(s.Matrix([[0,0,1]]))
    assert P.inv()*s.Matrix([0,-4*H,H]) == s.Matrix([-4*H,-H/4,H])
    print('Sixth-order, source, flat limit and localization checks passed.')


if __name__ == "__main__":
    exact()
    gamma()
