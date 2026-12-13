"""Closed-string forward model. Numerical cross-checks for Chapter 11.
Use check_resolution.py for certified sup-norm gaps; these are diagnostics.
"""
import mpmath as mp
from itertools import count

if not __debug__:
    raise RuntimeError('Run without -O')
mp.mp.dps = 86
M = [mp.zeta(2*k+3) for k in range(24)]
err = mp.mpf("1e-58")


def fmt(seq):
    return ' '.join(mp.nstr(v,12) for v in seq)


def target(s):
    # g = (V-1)/(2stu) at t=0. Differentiate log Gamma, no zeta used here.
    u = -s
    f = lambda x: mp.loggamma(1-x)-mp.loggamma(1+x)
    return (mp.diff(f,0)-mp.diff(f,u))/(-2*s*s)


def gamma_check():
    for s in (mp.mpf('0.25'), mp.mpc('0.4','0.2'), mp.mpf('0.8')):
        def V(t):
            return mp.fprod(mp.gamma(1-z)/mp.gamma(1+z) for z in (s,t,-s-t))
        v = -mp.diff(V,0)/(2*s*s)
        poles = mp.nsum(lambda j: 1/(j*(j*j-s*s)),[1,mp.inf])
        series = mp.nsum(lambda k: mp.zeta(2*k+3)*s**(2*k),[0,mp.inf])
        assert max(abs(z-v) for z in (poles, series, target(s))) < err
        print("11a forward",fmt([s, v]))
    # Small t at fixed s; the coefficient at s=t=0 comes from weight 3.
    h=mp.mpf('1e-15')
    value=(mp.fprod(mp.gamma(1-z)/mp.gamma(1+z) for z in (h,h,-2*h))-1)/(-4*h**3)
    assert abs(value-M[0]) < mp.mpf('1e-26')


def solve(x, m=None):
    if m is None:
        m=M[:len(x)]
    return list(mp.lu_solve(mp.matrix([[t**i for t in x] for i in range(len(x))]),mp.matrix(m)))


def residual(x, w, d):
    return max(abs(mp.fdot(w,[t**k for t in x])-M[k]) for k in range(d))


def gauss(n, show=True):
    # Generalized eigenvalues Hv x = Hshift v via Cholesky whitening.
    H=mp.matrix(n,n)
    J=mp.matrix(n,n)
    for i in range(n):
        for j in range(n):
            H[i,j], J[i,j]=M[i+j], M[i+j+1]
    S=mp.cholesky(H)**-1
    x=list(mp.eigsy(S*J*S.T, eigvals_only=True))
    w=solve(x)
    assert 0 < min(x) and max(x)<1 and min(w)>0 and residual(x,w,2*n)<err
    deficit=M[2*n]-mp.fdot(w,[t**(2*n) for t in x])
    assert deficit>0
    if show and n<=3:
        print("11b Gauss", n, "x", fmt(x), "w", fmt(w), "deficit", mp.nstr(deficit,11))
    return x,w


def mixed(n,r):
    x,w=gauss(n,False)
    free=n-r
    base=[mp.nint(10**9*t)/10**9 for t in x[:free]]
    if r:
        def eqs(*u):
            W=u[:n]
            X=base+list(u[n:])
            return [mp.fdot(W,[t**k for t in X])-M[k] for k in range(n+r)]
        result=mp.findroot(eqs,w+x[free:],tol=mp.mpf('1e-73'))
        w=list(result[:n]); x=base+list(result[n:])
    else:
        x=base; w=solve(x)
    assert 0<min(x) and max(x)<1 and min(w)>0 and residual(x,w,n+r)<err


def tower(d):
    levels=[1/mp.mpf(j)**2 for j in range(1,d+1)]
    w=solve(levels)
    contiguous = min(w)
    for j in count(d+1):
        if min(w)>0:
            break
        assert j<500
        y=1/mp.mpf(j)**2
        v=1/mp.mpf(j)**3
        c=solve(levels,[v*y**i for i in range(d)])
        w=[a-b for a,b in zip(w,c)]
    levels.extend(1/mp.mpf(i)**2 for i in range(d+1,j))
    w.extend(1/mp.mpf(i)**3 for i in range(d+1,j))
    assert residual(levels,w,d)<err
    L=len(w)
    while len(w)>d:
        part=levels[:d+1]
        null=[1/mp.fprod(a-b for b in part if a!=b) for a in part]
        lam,k = min((w[i]/a,i) for i,a in enumerate(null) if a>0)
        for i,t in enumerate(null):
            w[i]-=lam*t
        levels.pop(k)
        w.pop(k)
    assert residual(levels,w,d)<err and min(w)>0
    print("11c old",d,"min first d",mp.nstr(contiguous,9),"L",L,
          "levels",[int(mp.nint(t**(-mp.mpf("0.5")))) for t in levels])
    if d==4: print("11c weights", fmt(w))


def dilate(ell):
    n=len(ell)
    def trial(lam):
        x=[lam/j**2 for j in ell]
        return mp.fdot(solve(x),[a**n for a in x])-M[n]
    lam=mp.findroot(trial,(mp.mpf("0.999"),mp.mpf("1.001")))
    x=[lam/j**2 for j in ell]; w=solve(x)
    assert lam>0 and residual(x,w,n+1)<err
    print("11d rescale",ell,"lambda",mp.nstr(lam,13),"weights",fmt(w))
    return min(w)


if __name__=="__main__":
    gamma_check()
    for n in range(1,7):
        gauss(n)
    for n in range(2,5):
        for r in range(n+1):
            mixed(n,r)
    print("11b mixed positions, all r with 2<=n<=4")
    for d in range(2,7):
        tower(d)
    for s in [(1,2),(1,2,3),(1,2,3,5),(1,2,3,4,6)]:
        assert dilate(s)>0
    assert dilate((1,2,3,4))<0
