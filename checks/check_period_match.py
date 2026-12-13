"""Chapter 10. Four independent routes to an elliptic period and its slope.
All complete elliptic integrals use the parameter, not the modulus.
"""
import mpmath as mp
import sympy as sp
from math import comb

if not __debug__:
    raise RuntimeError("Run without -O")


def kallen(x,y,z):
    return (x-y-z)**2-4*y*z


def map_energy(w):
    return (w+1)**3*(w-3)/((w-1)**3*(w+3))


def normalizer(w):
    return mp.sqrt((w-1)**3*(w+3))


def phase_space(w):
    # This uses the linear interpolation in sin², not the fractional substitution.
    a,b=(w-1)**2,(w+1)**2
    def integrand(theta):
        u=4+(a-4)*mp.sin(theta)**2
        return 2/mp.sqrt(u*(b-u))
    return mp.quad(integrand,[0,mp.pi/2])/(2*mp.pi)


def pendulum(m):
    # Initial tangent m matches the turning angle of the full nonlinear motion.
    # Integrate with theta=theta_0 (1-u^2), avoiding the endpoint cancellation.
    alpha=2*mp.asin(mp.sqrt(m))
    def sample(u):
        if u==0:
            return mp.sqrt(2*alpha/mp.sin(alpha))
        # 2(cos(theta)-cos(alpha)) = 4 sin((alpha+theta)/2)sin((alpha-theta)/2)
        return alpha*u/mp.sqrt(mp.sin(alpha*(1-u*u/2))*mp.sin(alpha*u*u/2))
    return 2*mp.quad(sample,[0,1])/mp.pi


def forbidden(m):
    # From alpha to 2*pi-alpha, a *single* forbidden interval.
    alpha=2*mp.asin(mp.sqrt(m))
    d=mp.pi-alpha
    def sample(u):
        if u==0:
            return mp.sqrt(2*d/mp.sin(alpha))
        return d*u/mp.sqrt(mp.sin(alpha+d*u*u/2)*mp.sin(d*u*u/2))
    return 2*mp.quad(sample,[0,1])/mp.pi


def count_steps():
    pos={(0,0):1}
    for length in range(33):
        val=pos.get((0,0),0)
        assert val==(0 if length%2 else comb(length,length//2)**2)
        nxt={}
        for (x,y),weight in pos.items():
            for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                idx=(x+dx,y+dy)
                nxt[idx]=nxt.get(idx,0)+weight
        pos=nxt
    print("10e closed lattice walks up to 32 steps")


def symbolic():
    w=sp.Symbol("w")
    m=map_energy(w)
    assert sp.cancel(1-m-16*w/((w-1)**3*(w+3)))==0
    assert sp.cancel(m.diff(w)-48*m/((w*w-1)*(w*w-9)))==0
    u=sp.Symbol('u')
    assert sp.expand(kallen(w*w,u,1)-((w-1)**2-u)*((w+1)**2-u))==0
    r=m.subs(w,4)
    assert r==sp.Rational(125,189)
    assert 256*(1-r+r*r)**3/(r*r*(1-r)**2)==sp.Rational(21302308926361,8930250000)
    assert (m.diff(w)/(2*w)).subs(w,4)==sp.Rational(50,1323)
    print("10f phase-space discriminant, parameter and d/dt, nonintegral rational j")


def compare():
    mp.mp.dps=48
    tol=mp.mpf('1e-40')
    for w in map(mp.mpf,["3.025","3.5","4","5"]):
        m=map_energy(w)
        z=4/mp.sqrt(m)
        Q=2*mp.ellipk(m)/mp.pi
        Qc=2*mp.ellipk(1-m)/mp.pi
        P=phase_space(w)
        Y=2*normalizer(w)*P
        # Direct return series with tail bounded by m^(N+1)/(1-m).
        terms=1+int(mp.log(tol*(1-m))/mp.log(m))
        term=total=mp.mpf(1)
        for j in range(1,terms+1):
            term*=m*(2*j-1)**2/(4*j*j)
            total+=term
        deriv=mp.diff(phase_space,w)/(2*w)
        param_prime=24*m/(w*(w**2-1)*(w**2-9))
        stretch=(3/(w-1)+1/(w+3))/(4*w)
        K=lambda y:2*mp.ellipk(y)/mp.pi
        dQ=mp.diff(K,m)
        dQc=mp.diff(K,1-m)
        residuals=[total-Q,pendulum(m)-Q,forbidden(m)-Qc,Y-Q,
                   2*normalizer(w)*(deriv+stretch*P)-param_prime*dQ,
                   Q*dQc+Qc*dQ-1/(mp.pi*m*(1-m))]
        assert max(abs(i) for i in residuals)<tol
        print("10g  w m z Q Qc Phi3 dPhi/dt Q' Q'(1-m) terms max_err",
            *(mp.nstr(v,13) for v in (w,m,z,Q,Qc,P,deriv,dQ,dQc)),terms,
            mp.nstr(max(abs(i) for i in residuals),3))
    y=mp.findroot(lambda v: map_energy(v)-mp.mpf(64)/189,(3.1,3.8))
    assert abs(2*normalizer(y)*phase_space(y)-2*mp.ellipk(mp.mpf(64)/189)/mp.pi)<tol
    print("10h complementary total energy",mp.nstr(y,17),"t' =",mp.nstr(y*y,17))


if __name__=="__main__":
    count_steps()
    symbolic()
    compare()
