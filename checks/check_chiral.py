"""Two checks of chiral calculations in chapter 13.

The first uses two independent local Frobenius solutions at the midpoint,
before any normalization by a gamma function. The second enumerates
monomials in the boson oscillators, with no matrix commutator identities
assumed. Counts use the spectrum with the ground energy subtracted.
"""
import math
from functools import lru_cache
from itertools import product
from mpmath import mp
import sympy as sp

if not __debug__:
    raise RuntimeError("do not run optimized")

mp.dps = 63


def recoupling():
    r = mp.sqrt(3)/2
    A = mp.diag([-mp.mpf(3)/2, mp.mpf(1)/2])
    B = mp.matrix([[0, -r], [-r, 1]])
    P = mp.matrix([[-mp.mpf(1)/2, r], [r, mp.mpf(1)/2]])
    for level in (2, 3, 8, 10, 25):
        h = mp.mpf(1)/(level+2)
        partial = mp.eye(2)
        midpoint = mp.eye(2)
        for n in range(1, 220):
            m = h*B*partial
            for i,j in product(range(2), repeat=2):
                m[i,j] /= n-h*(A[i,i]-A[j,j])
            partial += m
            midpoint += m*mp.mpf(2)**(-n)
        Y = midpoint*mp.diag([mp.mpf(2)**(-h*A[i,i]) for i in range(2)])
        C = (P*Y)**-1*Y
        v = 1/(2*mp.cos(mp.pi*h))
        def b(x):
            return r*mp.gamma(1+2*x)**2/(mp.gamma(1+x)*mp.gamma(1+3*x))
        expected = mp.matrix([[-v,b(h)],[b(-h),v]])
        assert mp.norm(C-expected) < mp.mpf("1e-54")
        D = mp.diag([1,mp.sqrt(C[1,0]/C[0,1])])
        F = D**-1*C*D
        assert max(mp.norm(F.T*F-mp.eye(2)),mp.norm(F-F.T)) < mp.mpf('1e-52')
        series = mp.fsum((mp.mpf(2)**(n+1)-1-mp.mpf(3)**n)*mp.zeta(n)*h**n/n
                         for n in range(2,500))
        assert abs(mp.log(C[1,0]/r)-series) < mp.mpf('1e-55')
        print('level',level,'raw',*(mp.nstr(x,11) for x in C),
              'normalized off-diagonal',mp.nstr(F[0,1],11))


@lru_cache(None)
def basis(e):
    if e < 0:
        return ()
    if e == 0:
        return ((),)
    return tuple((m,)+p for m in range(1,e+1) for p in basis(e-m)
                 if not p or p[0]>=m)


@lru_cache(None)
def J(e, n, charge):
    # Columns are monomials of energy e, the image has energy e-n.
    dom, cod = basis(e), basis(e-n)
    m = sp.zeros(len(cod),len(dom))
    for k,p in enumerate(dom):
        q = list(p)
        if n<0:
            q.append(-n)
            m[cod.index(tuple(sorted(q))),k] = 1
        elif n>0 and n in q:
            q.remove(n)
            m[cod.index(tuple(q)),k] = n*p.count(n)
        elif n==0:
            m[k,k] = charge
    return m


@lru_cache(None)
def L(e, n, charge):
    # Half the normally ordered sum J_{n-i} J_i. Each positive mode is
    # bounded by e and each negative mode has magnitude at most e-n.
    f = sp.zeros(len(basis(e-n)),len(basis(e)))
    for i in range(n-e,e+1):
        k, j = sorted((i,n-i))
        f += J(e-j,k,charge)*J(e,j,charge)/2
    return f


def pole(e, s, charge):
    # h=2, the left letters are -dJ and T and the right letters dJ and T.
    d = len(basis(e))
    top = sp.diag(6,sp.Rational(1,2))
    target = sp.kronecker_product(top,sp.eye(d))
    xy = sp.zeros(2*d)
    yx = sp.zeros(2*d)
    for j in range(4):
        k=s+2-j
        u=(-1)**j*math.comb(3,j)
        def x(n, i):
            if i==0: return (k+1)*J(n,k,charge)
            return L(n,k,charge)
        def y(n, i):
            if i==0: return (k-1)*J(n,-k,charge)
            return L(n,-k,charge)
        for a,b in product(range(2),repeat=2):
            f=x(e+k,a)*y(e,b)
            g=y(e-k,b)*x(e,a)
            r,c=slice(d*a,d*a+d),slice(d*b,d*b+d)
            xy[r,c] += u*f
            yx[r,c] += u*g.T
            assert f-g == ([
                [(k**3-k), k*(k+1)*charge],
                [k*(k-1)*charge, 2*k*(e+charge**2/2)+sp.Rational(k**3-k,12)]
                ][a][b])*sp.eye(d)
    for a,b in product(range(2),repeat=2):
        r,c=slice(d*a,d*a+d),slice(d*b,d*b+d)
        assert xy[r,c]-yx[r,c].T == target[r,c]
    size=lambda x:sum(len(basis(i)) for i in range(x+1))
    assert xy.rank() <= size(e+2+s) and yx.rank() <= size(e+1-s)
    if e==2 and charge==0 and s in (0,2,4):
        print('e=2 shift',s,'ranks',xy.rank(),yx.rank(),xy,yx)
    if s==e+2:
        assert yx==sp.zeros(2*d)
        assert xy.rank()==2*d


def counts():
    # The extremal toy graded vector space has one state at 0 and each h>=2.
    step=[1,0]+[1]*63
    seq=[1]+[0]*64
    for _ in range(12):
        seq=[sum(step[j]*seq[h-j] for j in range(h+1)) for h in range(65)]
    assert sum(seq)==sum(math.comb(12,j)*math.comb(64-j,j) for j in range(13))
    assert sum(seq)==5053491824239 and sum(seq)>2**42
    for k in range(20):
        a=24*2**k+18+4*k
        assert 2*a-14-4*k==24*2**(k+1)+18+4*(k+1)


def boson(T):
    q=mp.exp(-1/T)
    # bound the missing sum of logarithms
    n=math.ceil(155*float(T)+5)
    assert T*q**(n+1)/((1-q)*(1-q**(n+1))) < mp.mpf("1e-55")
    return -T*mp.fsum(mp.log1p(-q**i) for i in range(1,n+1))


def partition(max_n=200):
    coeff=[1]+[0]*max_n
    for j in range(1,max_n+1):
        for i in range(j,max_n+1):
            coeff[i]+=coeff[i-j]
    assert coeff[:11]==[len(basis(i)) for i in range(11)]
    # A rational certificate for the missing probability in the last exercise.
    from fractions import Fraction as Q
    def partial(x,n):
        return sum((-x)**j/math.factorial(j) for j in range(n+1))
    def horner(x):
        y=0
        for c in coeff[100::-1]:
            y=y*x+c
        return y
    assert Q(140,99)**2 < 2 < Q(1414214,10**6)**2
    assert horner(partial(Q(1,6),11)) > 2934
    assert horner(partial(Q(10**6,6*1414214),12)) < 64936
    assert 2934**140*811**99 > (1000*64936)**99
    X,Y=mp.mpf(6),mp.sqrt(2)*6
    a,b=horner(mp.exp(-1/X)),horner(mp.exp(-1/Y))
    print("prefix, lower and actual tail",*(mp.nstr(x,10) for x in
          (a,b,1-b/a**mp.sqrt(2),1-b/mp.exp(boson(Y)/Y))))
    for N in (1,10,50,100,200):
        def cut(T):
            return T*mp.log(mp.polyval(coeff[N::-1],mp.exp(-1/T)))
        def gap(T):
            return cut(mp.sqrt(2)*T)-2*cut(T)
        T=mp.findroot(gap,(mp.mpf('0.74')*mp.sqrt(N),mp.mpf('1.1')*mp.sqrt(N)))
        assert gap(T-mp.mpf('.001'))>0>gap(T+mp.mpf('.001'))
        print('cutoff',N,'one sign change at',mp.nstr(T,11))
    for T in map(mp.mpf,('.5','1','2','3','5','10')):
        v=boson(mp.sqrt(2)*T)-2*boson(T)
        u=boson(2*T)+boson(T)-4*boson(mp.sqrt(5)*T/2)
        assert v>0 and u>0
        print('T and full boson gaps',*(mp.nstr(x,11) for x in (T,v,u)))


if __name__ == '__main__':
    recoupling()
    for e in range(5):
        for s in range(-e-2,e+3):
            for charge in (sp.Integer(0),sp.Rational(2,3)):
                pole(e,s,charge)
    counts()
    partition()
    print('All midpoint, finite-mode, count and finite-temperature checks passed.')
