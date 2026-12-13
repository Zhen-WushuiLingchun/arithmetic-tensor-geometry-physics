"""Signed sectors, dimensions and the finite reward staircase in chapter 7."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
from math import comb
import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O")


def signed_blocks():
    # Each mode contains one orbital per color. Work with all bases of a row space.
    seen = total = 0
    for base in (sp.Matrix([[1, 2, -3]]), sp.Matrix([[1, 0, 1], [0, 1, 4]]),
                 sp.Matrix([[1, 1, 0], [0, 0, 1]])):
        r = base.rows
        choices = [p for p in combinations(range(3),r) if base[:,p].det()]
        for n in range(1, 6):
            exact = sp.kronecker_product(base,sp.eye(n))
            blocks = {}
            for chosen in product(choices, repeat=n):
                sets = tuple(tuple(j for j,B in enumerate(chosen) if i in B)
                             for i in range(3))
                k = tuple(map(len, sets))
                cols = [n*i+j for i,S in enumerate(sets) for j in S]
                det = exact[:,cols].det(method="domain-ge")
                assert det != 0
                blocks.setdefault(k, {})[sets] = det
            for k, state in blocks.items():
                seen += 1
                total += len(state)
                for j in range(3):
                    proj = {S[:j]+S[j+1:] for S in state}
                    assert len(proj) == len(state)  # no shared column between distinct rows
                    weights = Counter()
                    for S, det in state.items():
                        weights[S[j]] += det*det
                    assert len(weights) == comb(n,k[j]) and len(set(weights.values())) == 1
    return seen, total


def activation():
    slices = [sp.Matrix(3,3,lambda i,j: sp.LeviCivita(i,k,j)) for k in range(3)]
    x = sp.symbols('x:3')
    def span(z):
        return sum((zj*M for zj,M in zip(z,slices)), sp.zeros(3))
    assert span(x).det() == 0 and span((1,0,0)).rank() == 2
    P = sum((sp.kronecker_product(M,M) for M in slices),sp.zeros(9))
    one = sp.Matrix([int(i==j) for i in range(3) for j in range(3)])
    swap = sp.Matrix(9,9,lambda i,j:int(i==3*(j%3)+j//3))
    assert P == one*one.T-swap
    assert P.rank()==9 and abs(P.det())==2
    unsigned = span((1,1,1)).applyfunc(abs)
    assert unsigned.det()==2
    return P.det()


def rewards():
    # z=exp(mu), all comparisons are rational including every tie at a transition.
    count = 0
    for n in range(1, 34):
        vals = {Fraction(1,7),Fraction(1),Fraction(6,5),Fraction(5,2),Fraction(21)}
        vals.update(Fraction(n+1-j,j) for j in range(1,n//2+1))
        C = [comb(n,j) for j in range(n+1)]
        for z in vals:
            scores = { (l,n-l-r,r):C[l]*C[r]*z**(n-l-r)
                       for l in range(n+1) for r in range(n+1-l) }
            if z < 1:
                pick = (n//2,0,n-n//2)
            else:
                j = min(n//2,(n+1)//(1+z))
                pick = j,n-2*j,j
            assert scores[pick] == max(scores.values())
            count += 1
    return count


if __name__ == '__main__':
    print("07s  sectors, signed determinants:", *signed_blocks())
    print("07t  one copy max rank 2, two-copy rank 9, determinant", activation())
    print("07u  rational score grids including ties:", rewards())
