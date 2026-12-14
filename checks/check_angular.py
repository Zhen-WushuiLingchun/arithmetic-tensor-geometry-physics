"""Fixed-weight amplitude coordinates. Exact finite tests, not a proof of
independence of any special function value. The angle and moment matrices
are computed without specializing zeta values. The Laurent matrix uses
Zagier--Zerbini (35),(47); the Fourier matrix uses the divisor sums.
"""
from functools import lru_cache
from math import factorial, comb
import sympy as sp

if not __debug__:
    raise RuntimeError('do not run optimized')

R=sp.Rational
z,q=sp.symbols('z q')
X,Y=(3+z)/4,(1-z)/4


def pairs(w):
    return [((w-3*b)//2,b) for b in range(1,w//3+1) if (w-b)%2==0]


def angle_columns(w):
    return [sp.Poly(X**a*Y**(b-1),z) for a,b in pairs(w)]


def derivative(w, k):
    # Differentiate the closed-string exponential at Z3=1, all other Z=0.
    # Use t,u in terms of cos(theta) to form s^n+t^n+u^n directly.
    n=w-3*(k-1)
    power=1-R(1,2**(n-1))*sum(comb(n,2*i)*z**i for i in range(n//2+1))
    pol=sp.Poly(R(2,n)*power*(2*Y)**(k-1)/factorial(k-1),z)
    return pol.exquo(sp.Poly(Y,z))


def jacobian(w, h, columns):
    grid=[R(i,h) for i in range(h)]
    readings=sp.Matrix([[p(t) for p in columns] for t in grid])
    assert readings.det()
    data=[derivative(w,k) for a,k in pairs(w)]
    deriv=sp.Matrix([[p(t) for p in data] for t in grid])
    J=readings.inv()*deriv
    assert J.is_lower
    assert [J[i,i] for i in range(h)]==[R(2**k,factorial(k-1)) for a,k in pairs(w)]
    for i,p in enumerate(data):
        assert sum(J[j,i]*columns[j].as_expr() for j in range(h)).expand()==p.as_expr()
    return J


def moments(D,h,columns):
    @lru_cache(None)
    def mean(n):
        return sp.rf(R(1,2),n)/sp.rf(R(D-1,2),n)
    t=sp.Matrix([[sum(c*mean(k+j) for (k,),c in p.terms()) for p in columns]
                 for j in range(h)])
    assert t.det()!=0
    return t


def zz(w,h,columns):
    # ZZ (47) calculated over its four integer summation indices.
    top=(w-1)//2
    gamma=sp.zeros(top,h)
    for i,(p,r) in enumerate(pairs(w)):
        for a in range(p+1):
            b=p-a
            for c in range(r):
                d=r-1-c
                k=b+c+1
                n=k+2*a+c+3*d+1
                assert n+k==w
                gamma[k-1,i]+=(-1)**d*3**a*2**(c+d+1)*comb(a+b,a)*comb(c+d,c)
        for k in range(1,top+1):
            assert gamma[k-1,i]==(-1)**(w-1)*2**(w-2)*columns[i].nth(k-1)
    assert gamma[:h,:].det()!=0
    assert gamma[top-h:,:].det()!=0
    graph=sp.zeros(h,h)
    for i in range(h):
        ell=w-top+i
        for k in range(1,top+1):
            n=w-k
            if n<=ell:
                c=ell-n
                graph[i,:]+=R(-1,2)**n*(-1)**(k-1)*sp.factorial2(2*k-3)*gamma[k-1,:]/(6**c*factorial(c))
    assert graph.det()!=0
    return gamma,graph


def convolution(a,b):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(len(a)))


@lru_cache(None)
def basis(h,a,b):
    if a==b==0:
        return (1,)+(0,)*h
    if a:
        return convolution((3,)+tuple(720*sp.divisor_sigma(i,3) for i in range(1,h+1)),basis(h,a-1,b))
    return convolution((2,)+tuple(-1008*sp.divisor_sigma(i,5) for i in range(1,h+1)),basis(h,a,b-1))


def fourier(w,h):
    # Independent Euler product for Delta; 3 E4 has constant 3, not 1.
    delta=(0,1)+(0,)*(h-1)
    for i in range(1,h+1):
        delta=convolution(delta,tuple((-1)**(j//i)*comb(24,j//i) if j%i==0 else 0 for j in range(h+1)))
    G=sp.Matrix([convolution(delta,basis(h,a,b-1))[1:] for a,b in pairs(w)]).T
    assert G.det()!=0
    return G


def formal_coefficients(limit):
    # Use elementary-symmetric recurrence for power sums, then differentiate
    # in the formal energy. This route does not use the formula for log V in X,Y.
    a,b=sp.symbols('X Y')
    Z={n:sp.Symbol('Z'+str(n)) for n in range(3,limit+1,2)}
    P=[sp.Integer(3),sp.Integer(0),2*a]
    V=[sp.Integer(1),sp.Integer(0),sp.Integer(0)]
    for n in range(3,limit+1):
        P.append(sp.expand(a*P[n-2]+b*P[n-3]))
        V.append(sp.expand(sum(2*P[j]*Z[j]*V[n-j] for j in range(3,n+1,2))/n))
        assert set(sp.Poly(V[n],a,b).monoms())==set(pairs(n)) if n!=4 else V[n]==0
    assert sp.expand(25*P[3]*P[7]-21*P[5]**2)==0
    for n in (9,10,12,13,15):
        print(n,V[n])


def noise(columns):
    # Absolute, coordinatewise perturbations, in the unscaled coefficients.
    for points,cost in [((0,R(1,2)),R(49600,289)),
                        ((R(9,10),R(99,100)),R(1556648768000,2330667))]:
        M=sp.Matrix([[p(t) for p in columns] for t in points])
        T=M.inv()
        assert T.norm(sp.oo)==cost
        # The same errors (+1,-1) attain the worst case in the second row.
        err=sp.Matrix([1,-1])
        assert (T*err)[1]==cost
        assert M*(T*err)==err
        print("12 z",points,"inverse infinity norm",cost)


def main():
    formal_coefficients(28)
    cases=0
    for w in range(3,51):
        h=len(pairs(w))
        if h==0:
            continue
        cols=angle_columns(w)
        J=jacobian(w,h,cols)
        for D in (4,5,10):
            T=moments(D,h,cols)
        G,L=zz(w,h,cols)
        Q=fourier(w,h)
        if w==12:
            noise(cols)
            print("12 J",J,"10D moments",T,"ZZ gamma",G,"Laurent",L,"Fourier",Q)
            assert Q==sp.Matrix([[54,8],[10368,-12288]])
            assert L==sp.Matrix([[R(-105,32),0],[R(-155,64),R(-15,16)]])
        cases+=1
    j=1728*(3+z)**3/(z*(9-z)**2)
    c=sp.Symbol("c")
    l=2*c/(3+c)
    assert sp.cancel(j.subs(z,c*c)-256*(1-l+l*l)**3/(l*l*(1-l)**2))==0
    assert l.subs(c,R(96,157))==R(64,189)
    print(cases,"nonempty weights through 50; all rational rank, triangular, angle and cusp checks passed.")


if __name__=="__main__":
    main()
