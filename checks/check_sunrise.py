"""Chapter 15. Compare projective sectors, a Stieltjes transform and a
continuation using the inhomogeneous equation. None uses fitted constants.
"""
from math import factorial
import mpmath as mp
import sympy as sp

if not __debug__:
    raise RuntimeError("run without -O")


def polynomial(t):
    return t*(t-1)*(t-9)


def dpoly(t):
    return 3*t*t-20*t+9


def operator(t, f):
    return sp.diff(polynomial(t)*sp.diff(f, t), t)+(t-3)*f


def algebra():
    t, s, w, a, b, u = sp.symbols("t s w a b u")
    D2 = (w-1)**3*(w+3)
    m = (w+1)**3*(w-3)/D2
    ds = lambda x: sp.diff(x, w)/(2*w)
    A = ds(m)
    B = ds(D2)/(2*D2)
    P = polynomial(w*w)
    c = 36*(w+1)**2/(w*(w-1)*(w+3))
    assert sp.factor(P*A**2-c*m*(1-m)) == 0
    assert sp.factor(ds(P*A)-2*P*A*B-c*(1-2*m)) == 0
    assert sp.factor(P*B**2-ds(P*B)+w*w-3+c/4) == 0
    assert sp.factor(1-w*w*B+3/((w-1)*(w+3))) == 0
    assert sp.factor(w*w*A/(1-m)-3*(w+1)**2/(2*(w-1)*(w+3))) == 0
    kernel = 1/(s-t)
    assert sp.factor(operator(t, kernel)-operator(s, kernel)) == 0
    g = sp.Function("g")(s)
    rhs = -polynomial(s)*(g.diff(s)/(s*(s-t))+t*g/(s**2*(s-t)**2))
    assert sp.factor(polynomial(s)*((g/s)*kernel.diff(s)-(g/s).diff(s)*kernel)-rhs) == 0
    v = u/a+1/(1-a)
    assert sp.factor((s-v)*a*(1-a)+s*a*a-(s+u-1)*a+u) == 0
    assert sp.factor((s+u-1)**2-4*s*u-((s-u-1)**2-4*u)) == 0
    f = (1+a+a*b)*(1+b+a*b)-t*a*b
    x, y = a*b, a
    assert sp.expand((1+x+y)*(x+y+x*y)-t*x*y-a*f) == 0
    assert sp.factor(f.subs(t, 1)-(1+a)*(1+b)*(1+a*b)) == 0
    print("Simplex, sector, two quadratic roots, pullback, kernel, endpoint bracket OK.")


def density(s):
    w = mp.sqrt(s)
    D2 = (w-1)**3*(w+3)
    return 8*mp.elliprf(0, 16*w/D2, 1)/mp.sqrt(D2)


def disperse(t, d, angle=0):
    """For the upper lip, move the s ray slightly down, and vice versa."""
    turn = mp.exp(-1j*angle)
    def integrand(u):
        if not u:
            return mp.mpf(0)
        s = 9+turn*(1/u**2-1)
        return 2*turn*factorial(d)*density(s)/((s-t)**(1+d)*u**3)
    return mp.quad(integrand, [0, mp.mpf('.17'), mp.mpf('.5'), 1])


def projective_nodes(n):
    xs, ws = mp.gauss_quadrature(n, 'legendre')
    chain = [((1+x)/2, w/2) for x, w in zip(xs, ws)]
    return [(a*b, (1+a+a*b)*(1+b+a*b), 6*wa*wb)
            for a, wa in chain for b, wb in chain]


def sectors(nodes, t, d):
    return factorial(d)*mp.fsum(weight*(ab/(base-t*ab))**d/(base-t*ab)
                                 for ab, base, weight in nodes)


def step(x, a, b, delta, nterms=112):
    """Taylor expansion about any ordinary point, with y(x)=a, y'(x)=b."""
    c = [a, b]
    P = polynomial(x)
    A = dpoly(x)
    B = 3*x-10
    for n in range(nterms):
        r = (-6 if not n else -n*n*c[n-1])
        r -= A*(n+1)**2*c[n+1]+(B*n*(n+1)+x-3)*c[n]
        c.append(r/(P*(n+1)*(n+2)))
    y, dy = c[-1], 0
    for coeff in reversed(c[:-1]):
        dy, y = dy*delta+y, y*delta+coeff
    return y, dy


def start():
    """Regular solution at t=1 fixed by the elementary odd-square integral."""
    x = 1+mp.mpf('1.25')*1j
    c = [mp.pi**2/4]
    for n in range(108):
        r = (6 if n == 0 else n*n*c[n-1])
        c.append((r-(7*n*(n+1)+2)*c[n])/(8*(n+1)**2))
    y, dy = c[-1], 0
    for coeff in reversed(c[:-1]):
        dy, y = dy*(x-1)+y, y*(x-1)+coeff
    return x, y, dy


def continue_to(state, ways):
    x, a, b = state
    for goal in ways:
        while x != goal:
            limit = mp.mpf('.32')*min(abs(x-j) for j in (0, 1, 9))
            dest = x+(goal-x)*limit/abs(goal-x) if abs(goal-x) > limit else goal
            a, b = step(x, a, b, dest-x)
            x = dest
    return x, a, b


def ordinary():
    nodes = projective_nodes(50)
    for t in (mp.mpf(-3), mp.mpf(0), mp.mpf(1), mp.mpf(5), 7+3*mp.mpc(0, 1)):
        ans = [sectors(nodes, t, j) for j in range(3)]
        ref = [disperse(t, j) for j in range(2)]
        assert max(abs(x-y) for x,y in zip(ans,ref)) < mp.mpf('1.e-29')
        assert abs(polynomial(t)*ans[2]+dpoly(t)*ans[1]+(t-3)*ans[0]+6)<mp.mpf('1.e-27')
        if t == 1:
            assert abs(ans[0]-mp.pi**2/4)<mp.mpf('1.e-39')
            assert abs(ans[1]-mp.mpf(3)/4+mp.pi**2/16)<mp.mpf('1.e-39')
        print("S, S' at",mp.nstr(t,6),*(mp.nstr(v,14) for v in ans[:2]))


def physical(t):
    state = continue_to(start(), [1+6j, t+6j, t])
    ref = [disperse(t, j, mp.mpf('.58')) for j in (0,1)]
    assert max(abs(x-y) for x,y in zip(state[1:],ref)) < mp.mpf('1.e-34')
    for j in (0,1):
        assert abs(state[j+1].imag-mp.pi*mp.diff(density, t, j)) < mp.mpf('1.e-34')
    print("Upper lip S, S' at",mp.nstr(t,10),*(mp.nstr(v,18) for v in state[1:]))
    return state


if __name__ == "__main__":
    mp.mp.dps = 46
    algebra()
    ordinary()
    physical(mp.mpf(16))
    physical(mp.mpf(177)/11)
