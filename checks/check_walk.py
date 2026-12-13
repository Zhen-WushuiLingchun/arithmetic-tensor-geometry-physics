"""Chapter 9. Compare the position circuit to momentum blocks.
Certify all earlier steps for a first return using fixed-point integer bounds.
"""
from math import isqrt, sqrt, pi, sin, cos, asin
from fractions import Fraction as Q
from pathlib import Path
import sympy as sp
import numpy as np
import argparse

ROOT=Path(__file__).resolve().parents[1]
if not __debug__:
    raise RuntimeError("Run without -O")


def fixed(p,A,M,thresholds,limit,bits=96):
    """Rigorous intervals for the particular initial vector |0,0>.
    Capped coefficients are exact floors with denominator S. The matrix is a
    contraction with operator error <= 2/S. Apply it and round every output down.
    Comparing with exact unit vectors, the norm error is at most q*(2+ceil(sqrt(2p)))/S.
    For an outside projected vector we may use the very same additive bound.
    """
    assert 0<A<M and 0<min(thresholds)
    S=1<<bits
    B=isqrt((A*S*S)//M)
    C=isqrt(((M-A)*S*S)//M)
    assert B*B+C*C<=S*S
    rate=2+isqrt(2*p-1)+1
    x,y=[S]+[0]*(p-1),[0]*p
    todo=sorted(thresholds)
    rows=[]
    for q in range(1,limit+1):
        a=[(B*u+C*v)>>bits for u,v in zip(x,y)]
        b=[(C*u-B*v)>>bits for u,v in zip(x,y)]
        x,y=a[-1:]+a[:-1],b[1:]+b[:1]
        floor=isqrt(sum(v*v for v in x[1:])+sum(v*v for v in y[1:]))
        lo=max(0,floor-rate*q)**2
        hi=(floor+1+rate*q)**2
        while todo:
            d=todo[0]
            if lo*10**d>S*S:
                break
            if hi*10**d>S*S:
                raise ValueError(f"Threshold unresolved at q={q}, 10^-{d}. Increase precision.")
            rows.append((todo.pop(0),q,lo,hi,S*S))
        if not todo: return rows
    raise ValueError(f"no return yet: {todo}")


def block_loss(p,a,q):
    # Odd p only. Average amplitudes after pairing k and p-k.
    assert p%2
    c=1.
    s=0.
    for k in range(1,p//2+1):
        phi=2*pi*k/p
        th=asin(sqrt(a)*sin(phi))
        if q%2:
            c+=2*cos(q*th)*cos(phi)/cos(th)
        else:
            c+=2*cos(q*th)
            s+=2*sqrt(1-a)*sin(q*th)*sin(phi)/cos(th)
    return 1-(c*c+s*s)/p**2


def firsts(write=False):
    tab=["sites\ta_num\ta_den\tdelta\tq\tlower_num\tupper_num\tdenominator"]
    for p,N,targets,cap in [(3,0,6,5200),(5,0,4,97000),(7,0,6,11800),
                            (7,168,2,4500),(7,1351,2,550),(7,11998,4,2300)]:
        a=Q(4*N,8*N+1) if N else Q(1,2)
        rows=fixed(p,a.numerator,a.denominator,range(1,targets+1),cap)
        for d,q,lo,hi,den in rows:
            assert abs(block_loss(p,float(a),q)-(lo+hi)/(2*den))<5e-11
            assert (hi-lo)*10**20<den
            tab.append(f"{p}\t{a.numerator}\t{a.denominator}\t1e-{d}\t{q}\t{lo}\t{hi}\t{den}")
        print(f"09a p={p}, a={a}: ",*(f"{q}:{lo/den:.9g}" for d,q,lo,hi,den in rows))
    data="\n".join(tab)+"\n"
    out=ROOT/"docs/walk-returns.tsv"
    if write:
        out.write_text(data,encoding='utf-8',newline='\n')
    else:
        assert out.read_text(encoding='utf-8')==data


def records():
    """Recreate the vertical risers of the plot and the integer decimation check."""
    for p,expected in [(5,[2,16,42,60,102,264,6142,28086,68720,96806]),
                       (7,[2,42,140,182,322,504,826,2156,11606])]:
        found=[]
        low=1.
        for q in range(1,100001):
            val=block_loss(p,.5,q)
            if val<low-1e-12:
                found.append(q)
                low=val
        assert found==expected
    a,b,c,d,s=1,0,-19,-21,128
    hits={}
    for j in range(1,830):
        for k in (3,4,5,6):
            if (s*s-c*c-d*d)*10**k<=s*s:
                hits.setdefault(k,14*j)
        a,b,c,d,s=c,d,49*s-87*c-16384*a,-87*d-16384*b,128*s
    assert hits=={3:2156,4:2156,5:11606,6:11606}
    print("09d record steps up to 100000; exact 14-step recurrence:",hits)


def operators():
    rng=np.random.default_rng(1073)
    count=0
    for p in (3,5,7,13):
        z=np.exp(2j*pi/p)
        for a in [.05,4/9,.5,.98]:
            C=np.array([[sqrt(a),sqrt(1-a)],[sqrt(1-a),-sqrt(a)]])
            U=np.array([np.diag([z**k,z**(-k)])@C for k in range(p)])
            Q=np.tile(np.eye(2,dtype=complex),(p,1,1))
            orig=np.zeros((p,2,2),complex)
            orig[0]=np.eye(2)
            twice=np.zeros((2*p,2,2),complex)
            twice[0]=np.eye(2)
            for q in range(1,121):
                Q=U@Q
                for stack in (orig,twice):
                    stack[:]=C@stack
                    stack[:,0,:]=np.roll(stack[:,0,:],1,axis=0)
                    stack[:,1,:]=np.roll(stack[:,1,:],-1,axis=0)
                v=rng.normal(size=2)+1j*rng.normal(size=2)
                v/=np.linalg.norm(v)
                av=Q.mean(axis=0)
                P=orig[0].conj().T@orig[0]
                L=np.linalg.norm(orig[1:]@v)**2
                assert np.linalg.norm(orig[0]-av)<1e-11
                assert np.linalg.norm(P-(1-L)*np.eye(2))<1e-11
                assert abs(block_loss(p,a,q)-L)<1e-11
                assert np.linalg.norm(twice[0]-(0 if q%2 else orig[0]))<1e-11
                D=max(np.linalg.svd(Q-np.eye(2),compute_uv=False)[:,0])
                if not q%2:
                    assert 2*D**2/p**2<=L+1e-11 and L<=D**2+1e-11
                else:
                    phi=2*pi/p
                    assert abs(D-2)<1e-11
                    assert L+1e-11>=2*(1-abs(cos(phi))/sqrt(1-a*sin(phi)**2))/p**2
                count+=1
    print(f"09b {count} position/Fourier steps, all-coin Gram matrices, odd gap, double covers")


def algebra():
    x=sp.Symbol("x")
    phi=sp.cyclotomic_poly(7,x)
    def b(k):
        return sum(x**(a*k%7) for a in (0,1,2,-2))
    for k in range(1,7):
        assert sp.rem(b(k)**2-(x**k-x**(7-k))*b(k)-2,phi,x)==0
    assert sp.rem(b(2)-x**2*b(1),phi,x)==sp.rem(b(1)*b(3)-2*x,phi,x)==0
    # Compute the norm by the real cyclotomic polynomial
    # 1 + sum_{i=1}^{(p-1)/2} (z^i+z^-i), evaluated at -6.
    sq=[]
    for p in sp.primerange(3,1001):
        z,z1=2,-6
        val=1
        for i in range((p-1)//2):
            val+=z1
            z,z1=z1,-6*z1-z
        u,v=0,1
        for i in range(p):
            u,v=v,u+2*v
        assert u==(-1)**((p-1)//2)*val
        assert u%2 and u%p==pow(2,(p-1)//2,p)
        if isqrt(u)**2==u: sq.append(p)
    assert sq==[7]
    for j in range(1001):
        N=169*(7*j+1)-1
        f=6*N+1
        norm=f**3-f**2*N-2*f*N*N+N**3
        assert norm%13==0 and norm%169==91*pow(N,3,169)%169
        assert N%7==0 and N%169==168 and (8*N+1)%13
    print("09c cyclotomic identities, Pell norms through p=997, squares:",sq,
          "; 1001 rational detunings")


if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument("--write",action="store_true")
    firsts(arg.parse_args().write)
    operators()
    algebra()
    records()
