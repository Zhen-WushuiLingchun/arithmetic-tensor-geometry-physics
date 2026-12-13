"""Chapter 7. Direct mode expansion, independent of the Wick proof.

Energies in the finite checks are doubled, so there are no floating point cutoffs.
"""
from __future__ import annotations
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, log2
import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O")


def energy(I):
    return sum(2*i+1 for i in I)


def basis(H):
    out = [()]
    for i in range((H+1)//2):
        out += [I+(i,) for I in out if energy(I)+2*i+1 <= H]
    return sorted(out, key=lambda s: (energy(s),s))


@lru_cache(maxsize=None)
def block(I, state, dest):
    """Apply exactly the coefficient mapping state into doubled energy dest."""
    if dest < 0:
        return {}
    choices = []
    for i in I:
        # ('+',r) raises by 2r+1; ('-',r) lowers by the same amount.
        terms = [(1,r,comb(r,i)) for r in range(i,(dest+1)//2)]
        terms += [(-1,r,(-1)**i*comb(r+i,i)) for r in state]
        choices.append(terms)
    out = Counter()
    for term in product(*choices):
        if energy(state)+sum(s*(2*r+1) for s,r,_ in term) != dest:
            continue
        inversions = sum(s < t for j,(s,_,_) in enumerate(term)
                         for t,_,_ in term[j+1:])
        coeff = (-1)**inversions
        work = set(state)
        for s,r,w in reversed(sorted(term, key=lambda t:-t[0])):
            if (r in work) == (s==1):
                coeff = 0
                break
            coeff *= w*(-1)**sum(u<r for u in work)
            work ^= {r}
        if coeff:
            out[tuple(sorted(work))] += coeff
    return {k:v for k,v in out.items() if v}


def pairing(I,J):
    if len(I)!=len(J):
        return 0
    return int((-1)**(comb(len(I),2)+sum(I)) *
               sp.Matrix([[comb(i+j,i) for j in J] for i in I]).det())


def crossing(I,J,beta,s):
    m = len(I)
    L = (energy(I)+energy(J))//2-1
    E = energy(beta)
    orders = [Counter(),Counter()]
    for j in range(L+1):
        change = energy(J)+2*(s-j)
        for d,(first,last) in enumerate(((J,I),(I,J))):
            sign = (-1)**(j+d*(m*m+1))
            via = E+(-1)**d * change
            for state,v in block(first,beta,via).items():
                for out,w in block(last,state,E).items():
                    orders[d][out] += sign*comb(L,j)*v*w
    return orders


def check(H,E,shifts):
    x,y = basis(H)[1:],basis(E)
    G = sp.Matrix([[pairing(i,j) for j in x] for i in x])
    assert abs(G.det())==1
    N = C = 0
    for I in x:
        for J in x:
            if len(I)!=len(J):
                continue
            target = pairing(I,J)
            for beta,s in product(y,shifts):
                p,m = crossing(I,J,beta,s)
                keys = p.keys()|m.keys()|{beta}
                assert all(p[k]+m[k] == target*(k==beta) for k in keys)
                N += 1
                C += sum(bool(p[k] and m[k]) for k in keys)
    return len(x),len(y),N,C


def shell(H,E,s):
    # The first wire is dualized on a downset, then restricted on both sides.
    # Labels of different even cardinalities really are mixed in the factor matrices.
    left = [I for I in basis(2*H)[1:] if not len(I)%2]
    right = [J for J in left if energy(J)==2*H]
    actions = [A for A in basis(2*E) if energy(A)==2*E]
    C = sp.Matrix([[pairing(I,J) for J in left] for I in left])
    inv = C.inv()
    assert all(z.is_Integer for z in inv)
    dual = inv.extract([left.index(J) for J in right],range(len(left)))
    norm = sp.kronecker_product(dual,sp.eye(len(actions)))
    cuts = []
    for d in (1,-1):
        via = basis(2*(E+H+d*s))
        # Each intermediate state is one column. The sign of the commutator is on X.
        X = sp.zeros(len(left)*len(actions),len(via))
        Y = sp.zeros(len(right)*len(actions),len(via))
        for col,g in enumerate(via):
            if energy(g)%2:
                continue
            j = E+H+s-energy(g)//2 if d==1 else energy(g)//2-E+H+s
            if j<0:
                continue
            for row,(I,A) in enumerate(product(left,actions)):
                L = energy(I)//2+H-1
                if j<=L:
                    val = (block(I,g,2*E).get(A,0) if d==1 else
                           block(I,A,energy(g)).get(g,0))
                    X[row,col] = d*(-1)**j*comb(L,j)*val
            for row,(J,A) in enumerate(product(right,actions)):
                Y[row,col] = (block(J,A,energy(g)).get(g,0) if d==1 else
                              block(J,g,2*E).get(A,0))
        cuts.append(norm*X*Y.T)
    r,t=len(right),len(actions)
    for i,a,j,b in product(range(r),range(t),range(r),range(t)):
        assert cuts[0][i*t+a,j*t+b]+cuts[1][i*t+b,j*t+a] == int(i==j and a==b)
    return r,t,len(left),sum(len(v) for v in cuts)


def count(H):
    # dynamic table for the product over the distinct positive odd parts
    P = [1]+[0]*(2*H)
    for j in range(1,len(P),2):
        for k in range(len(P)-1,j-1,-1):
            P[k] += P[k-j]
    return P


if __name__=='__main__':
    print("07a  letters, states, products, interfering entries:", check(10,7,range(-3,4)))
    assert pairing((0,1),(0,1))==1 and pairing((0,1),(0,2))==2
    assert pairing((0,2),(0,1))==-2 and pairing((0,2),(0,2))==-5
    print("07b  two-by-two signed Pascal minor verified")
    print("07e  integer duals, both cuts assembled", [shell(8,4,s)[:3] for s in [-1,0,1]])
    P = count(1606)
    assert [sum(P[:2*h+1]) for h in range(14)] == [len(basis(2*h)) for h in range(14)]
    print("07c  H, exact layer, cumulative, log2 D(H)/sqrt H")
    for h in (1,2,3,4,5,8,16,64,256,803,1024,1606):
        d=sum(P[:2*h+1])
        print(h,P[2*h],d,f"{log2(d)/h**0.5:.6f}")
    assert min(t for t in range(1,804) if P[2*t] >= 2**64) == 803
    print("07d  log2(4 D(2*803))",round(2+log2(sum(P)),6))
