"""The single crossed slice, incl. rectangular approximations.

The numerical compression uses a genuine complex generalized Schur decomposition
or kernels, with bases distinguished from their complex conjugates.  The discrete
part checks the actual paired grid, not only the closed rank expression.
"""
from itertools import product
import numpy as np
import scipy.linalg as la

if not __debug__:
    raise RuntimeError("Run without -O")


def limit(m,n):
    if n==m:
        return m*(m-1)//2
    r=n-m
    s=m%r
    return (m*n+s*(r-s))//2


def crossed(B,G):
    m,n=B.shape
    assert G.shape==(n,m)
    return np.einsum('ad,bc->abcd',B,G).reshape(m*n,m*n)


def compress(B,G):
    m,n=B.shape
    if m==n:
        b,g,U,V=la.qz(B,G.conj().T,output='complex')
        assert la.norm(U.conj().T@B@V-b)<1e-10
        assert la.norm(U.conj().T@G.conj().T@V-g)<1e-10
        return np.kron(U,V)[:,[i*n+j for i,j in product(range(m),range(n)) if i>j]]
    r=n-m
    V=la.null_space(B)[:,:r]
    T=np.kron(np.eye(m),V)
    if r>=m:
        return T
    C=la.null_space(V.conj().T)
    U=la.null_space(V.conj().T@G)[:,:m-r]
    sub=compress(U.conj().T@B@C, C.conj().T@G@U)
    return np.column_stack([T,np.kron(U,C)@sub])


def random_matrices():
    rng=np.random.default_rng(41034)
    count=0
    error=0.
    for m in range(1,9):
        for n in range(m,2*m+3):
            D=m*n
            L=limit(m,n)
            for k in range(5):
                z=lambda: rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
                B,G=z(),z().T
                if k==0: B[-1,:]=0
                if k==1: G[:,:m//2+1]=0
                if k==2: G=B.conj().T
                if k==3: B[:]=0
                W=crossed(B,G)
                T=compress(B,G)
                assert T.shape==(D,L)
                assert la.norm(T.conj().T@T-np.eye(L))<2e-10
                residual=la.norm(T.conj().T@W@T)
                assert residual<1e-9
                error=max(error,residual)
                vals=la.svdvals(np.eye(D)-W)
                assert L==0 or vals[L-1]>=1-1e-11
                count+=1
    print(f"06d  {count} complex compressions, max residual {error:.2e}; "
          "checked L-th singular values independently")


def matching(m,n):
    r=n-m
    big={}
    small={}
    for i,j in product(range(m),range(r,n)):
        source=i*n+j
        target=(j-r)*n+i
        exp=2*(j//r)-1-2*(i//r)
        if exp>0:
            big[source]=(target,exp)
        else:
            small[source]=(target,exp)
    gone=set(range(m*n))
    for u,(v,a) in big.items():
        gone.remove(u)
        gone.remove(v)
    return big,small,gone


def grids():
    count=0
    for m in range(1,51):
        for n in range(m+1,2*m+5):
            L=limit(m,n)
            U=m*n-m*(m+1)//2
            big,small,gone=matching(m,n)
            assert L<=U and len(big)+len(gone)==L and len(big)==m*n-L
            assert all(k<=-1 for v,k in small.values())
            count+=1
    print("06e ",count,"rectangles through (50,104), disjoint pairs and rank counts")


def exact():
    import sympy as sp
    count=0
    for m,n in [(1,4),(2,3),(2,4),(3,5),(4,6),(5,7),(3,8)]:
        D=m*n
        r=n-m
        L=limit(m,n)
        big,small,gone=matching(m,n)
        for t in [2,13]:
            b=sp.zeros(m,n)
            g=sp.zeros(n,m)
            for j in range(r,n): b[j-r,j]=sp.Integer(t)**(2*(j//r)-1)
            for i in range(m): g[i,i]=sp.Integer(t)**(-2*(i//r))
            W=sp.Matrix(D,D,lambda a,c:b[a//n,c%n]*g[a%n,c//n])
            H=sp.zeros(D,D)
            for u,(v,k) in big.items():
                H[u,u]=H[v,v]=1
                H[v,u],H[u,v]=-t**k,-sp.Rational(1,t**k)
            for R in range(len(big),L+1):
                if R>len(big):
                    j=sorted(gone)[R-len(big)-1]
                    H[j,j]=1
                assert H.rank()==R
                X=H+W
                assert X.trace()==D-L+R
                diff=X-sp.diag(*X.diagonal())
                assert diff.norm()**2<=sp.Rational(4*D,t*t)
                fidelity=X.trace()**2/(D*X.norm()**2)
                assert fidelity<=sp.Rational(D-L+R,D)
                assert fidelity>=sp.Rational(D-L+R,D)-sp.Rational(4,t*t)
                count+=1
    print("06f ",count,"exact rational trials over the tight range, including (4,6)")


def example24():
    S=np.eye(4)[:,[0,2,1,3]]
    I=np.eye(4)
    for c in (1.,.5):
        A=I-c*S
        seq=[]
        for t in [2.,10.,100.,1000.]:
            B=np.hstack([np.eye(2),np.zeros((2,2))])
            G=np.vstack([c*np.eye(2),t*np.eye(2)])
            order=[i*4+j for k in [0,2] for i,j in product(range(2),range(k,k+2))]
            W=crossed(B,G)[np.ix_(order,order)]
            H=np.block([[A,-A@S/t],[-t*S,I]])
            assert np.allclose(H,np.vstack([-A@S/t,I])@np.hstack([-t*S,I]))
            X=H+W
            T=la.norm(X)**2
            p=T/(la.norm(H)+la.norm(W))**2
            F=np.trace(X)**2/(8*T)
            assert abs(F-8/(8+la.norm(A)**2/t**2))<1e-13
            seq.append(p/(1-F))
        assert abs(seq[-1]-4/la.norm(A)**2)<1e-5
        print(f"06g  m=2 n=4 R=4 c={c}, p/(1-F):",*(f"{a:.6f}" for a in seq))


def waiting_times():
    """Outward rounding for the two bounds, without floating point sqrt."""
    from fractions import Fraction as Q
    from math import isqrt, ceil, floor

    def roots(x):
        x = Q(x)
        scale = 10**28
        j = isqrt(x.numerator * scale**2 // x.denominator)
        a,b = Q(j, scale),Q(j+1, scale)
        assert 0 <= a and a*a <= x < b*b
        return a,b

    m,n=2,4
    D,k=m*n,m**2-1
    for order,lo,hi in [(3,419,751),(4,6350,7501),(6,738073,750001)]:
        eps=Q(1,10**order)
        V=D*eps/(k*(1-eps))
        a=roots(m*m+(D-1)*V+k*V**2)
        h=roots(m*m+V)
        g=roots(m*m*k)
        c=roots(Q(m-1,m))
        b=roots(D*eps)
        d=roots(D)
        for i in [0,1]:
            factor=1-b[1-i]*(1+1/c[i])
            assert factor>0
            cost=2*g[i]*factor-b[1-i]*d[1-i]
            assert cost>0
            lower=cost**2/(eps*D**2)
            upper=k*(a[i]+h[i])**2/(eps*(D+k*V)**2)
            assert floor(lower)==lo and ceil(upper)==hi
        print(f"06h  epsilon=10^(-{order}): mean trials in [{lo}, {hi}]")


if __name__=="__main__":
    random_matrices()
    grids()
    exact()
    example24()
    waiting_times()
