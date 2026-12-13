"""Two observables of a single impurity.
Check signs, scales, and the zero crossing against a *different quadrature*.
All energies in the table refer to the outer positive band.
"""
from math import pi, sqrt
import numpy as np
from scipy.special import ellipk, ellipe, roots_legendre
from scipy.optimize import minimize_scalar, brentq

if not __debug__:
    raise RuntimeError("Run without -O")

# Independent contour integration. Integrate y first in E=2a cos x+2b cos y.
# sin(x/2) and cos(x/2) clear the moving endpoints for Im and Re.
v,weight=roots_legendre(128)
s2=np.sin((v+1)*pi/4)**2
c2=1-s2
weight=weight/4   # normalized by 1/pi


def contour(a,b,x):
    u=(2*a+2*b-x)/(4*a)
    v=1-u
    d=2*np.sqrt(a*(b-a*u*c2)*(1-u*s2))
    d2=2*np.sqrt(a*(b+a*v*c2)*(1-v*s2))
    B=weight@(1/d)
    A=weight@(1/d2)
    vx2=16*a*a*u*s2*(1-u*s2)
    vy2=16*a*u*c2*(b-a*u*c2)
    Phi=weight@((vx2+vy2)/d)/pi
    return A,B,Phi


def theoretical(a,b,m):
    s=sqrt(a*b)
    x=sqrt(4*(a-b)**2+16*a*b*m)
    A=ellipk(m)/(2*pi*s)
    B=ellipk(1-m)/(2*pi*s)
    Z=4*s*(ellipe(1-m)-m*ellipk(1-m))
    P=A/(A*A+B*B)
    Gamma=B/(A*A+B*B)
    return x,A,B,Z,P,Gamma


def independently(a,b,x):
    A,B,Phi=contour(a,b,x)
    h=1e-16  # complex step for each *real* integral, no differentiation of a cut
    Ap,Bp,_=np.imag(contour(a,b,x+1j*h))/h
    g=A-1j*B
    gp=Ap-1j*Bp
    def minus_ldos(V):
        return (g/(1-V*g)).imag/pi
    def delta(V):
        return (V*gp/(1-V*g)).imag/pi
    Z=brentq(delta,1e-10,6*sqrt(a*b))
    P=minimize_scalar(minus_ldos,method="bounded",bounds=(0.,10*sqrt(a*b)),
                      options={"xatol":1e-11}).x
    G=brentq(lambda V: minus_ldos(V)-minus_ldos(P)/2,P,20*sqrt(a*b))-P
    assert delta(Z*.98)>0>delta(Z*1.02)
    return np.array([A,B,Z,P,G,pi*pi*Phi/2,B*Ap-A*Bp])


def outer():
    err=np.zeros(7)
    count=0
    for a,b in [(1,1),(2,1),(.7,.2),(7,1)]:
        for m in [1/4,1/2,125/189,3/4,1/128,127/128,*np.linspace(.02,.98,27)]:
            x,A,B,Z,P,G=theoretical(a,b,m)
            expected=np.array([A,B,Z,P,G,Z,
                (x/(8*a*b))/(16*pi*a*b*m*(1-m))])
            val=independently(a,b,x)
            err=np.maximum(abs(val/expected-1),err)
            count+=1
            if abs(m-.5)>1e-5:
                assert (val[2]-val[3])*(.5-m)>0
            if a==1 and m in {1/4,1/2,125/189,3/4}:
                print("10a  m,x,A,B,rho,P,Gamma,Z,Phi",*(f"{q:.9f}" for q in
                      (m,x,A,B,B/pi,P,G,Z,2*Z/pi**2)))
        xstar=brentq(lambda x: np.subtract(*independently(a,b,x)[2:4]),
                     sqrt(4*(a-b)**2+2*a*b),sqrt(4*(a-b)**2+14*a*b))
        assert abs(xstar-2*sqrt(a*a+b*b))<1e-6
    print("10b ",count,"independent angular integrals and V searches; max relative "
          "errors A,B,Z,P,Gamma,Z(transport),Wronskian",err)
    assert max(err[[0,1,2,5,6]])<3e-10 and max(err)<3e-6


def finite():
    # Direct inversion on an asymmetric torus, incl. the rank and normalization.
    n,m=6,7
    a,b=2.,.7
    def hops(n):
        T=np.roll(np.eye(n),1,axis=1)
        return T+T.T
    H=a*np.kron(hops(n),np.eye(m))+b*np.kron(np.eye(n),hops(m))
    peak=np.zeros_like(H)
    peak[0,0]=1.
    err=0.
    for z in (2+.3j,4+.05j,3+1.7j,8+.2j):
        R=np.linalg.inv(z*np.eye(n*m)-H)
        g=R[0,0]
        gp=-(R@R)[0,0]
        for V in (-5.,.1,1.,4.,10.):
            S=np.linalg.inv(z*np.eye(n*m)-H-V*peak)
            assert np.linalg.matrix_rank(S-R,tol=1e-9)==1
            err=max(err,abs(S[0,0]-g/(1-V*g)),
                    abs(np.trace(S-R)+V*gp/(1-V*g)))
    print(f"10c  20 finite resolvents, trace and origin residual {err:.2e}")
    assert err<1e-10


def inner():
    # The proposed outer law does not extend through the internal saddle.
    for a,b in [(2.,1.),(4.,.25)]:
        for x in [.1,.3,a-b]:
            # In this band, every y contributes a pure imaginary x resolvent.
            def spectral(E):
                return weight@(2/np.sqrt((2*a)**2-(E-2*b*np.cos((v+1)*pi/2))**2))
            B=spectral(x)
            Bp=spectral(x+1e-17j).imag/1e-17
            assert Bp>0
            for V in (.1,1.,10.):
                g=-1j*B
                assert -(g/(1-V*g)).imag<B and (V*(-1j*Bp)/(1-V*g)).imag<0
    print("10d  anisotropic central band: no positive zero")


if __name__=="__main__":
    outer()
    finite()
    inner()
