"""Uniform error on the first d forward coefficients, using d-1 old levels.
Every comparison in certify() uses integers. No finite cutoff on the tower.
The table supplies feasible competitors only, never an exhaustion assumption.
"""
from functools import lru_cache
from math import comb, lcm
from fractions import Fraction as F
import argparse
from pathlib import Path

if not __debug__:
    raise RuntimeError("Do not turn off assertions")

CANDIDATES = {
    2: (1,),
    3: (1, 3),
    4: (1, 2, 4),
    5: (1, 2, 3, 6),
    6: (1, 2, 3, 4, 8),
    7: (1, 2, 3, 4, 6, 18),
    8: (1, 2, 3, 4, 5, 7, 16),
    9: (1, 2, 3, 4, 5, 6, 9, 24),
    10: (1, 2, 3, 4, 5, 6, 8, 15, 121),
    11: (1, 2, 3, 4, 5, 6, 7, 9, 15, 47),
}
BITS = 172
S = 1 << BITS

@lru_cache(None)
def zeta(s):
    """zeta(s) enclosed in [lo,hi] / S by Euler's series for eta(s)."""
    assert s >= 2
    n = BITS + 8
    den = lcm(*range(1, n+1))
    num = sum((-1)**j*(den//(j+1))**s *
              sum(comb(r, j) << (n-1-r) for r in range(j, n)) for j in range(n))
    scale = S*(1 << (s-1))
    bottom = (den**s << n)*((1 << (s-1))-1)
    low = num*scale//bottom
    high = -(-((num+den**s)*scale)//bottom)
    assert 0 < high-low <= 2
    return low, high

def step(A, j):
    # Multiply P by 1-j²x. Its l¹ coefficient norm gains 1+j².
    h = j*j
    return [(al-h*bh, ah-h*bl) for (al,ah),(bl,bh) in zip(A,A[1:])]

def evaluate(m, support):
    # A[k]/(S*B) encloses L(P x^k)/P(-1).
    A, B = m, 1
    for j in support:
        A, B = step(A, j), B*(1+j*j)
    return A, B

def weights(m, support, errL, errU):
    # Fitted moments m_k-e(-1)^k. Evaluate the cardinal polynomials.
    for i,j in enumerate(support):
        rest = support[:i]+support[i+1:]
        A, B = evaluate(m, rest)
        a,b = A[0]
        t = F(1)
        for u in rest:
            t *= 1-F(u*u, j*j)
        lo,hi = (F(a,S)-errU*B)/t, (F(b,S)-errL*B)/t
        yield (lo,hi) if t > 0 else (hi,lo)

def certify(d, support):
    m=[zeta(2*k+3) for k in range(d)]
    assert len(support) == d-1 and support[0] >= 1
    assert all(a < b for a,b in zip(support, support[1:]))
    [(a,b)], B0 = evaluate(m, support)
    errL, errU = F(a, S*B0), F(b, S*B0)
    assert a*b>0
    w = list(weights(m, support, errL, errU))
    assert min(u for u,v in w)>0 and all(u<=v for u,v in w)
    U = max(abs(a),abs(b))  # U / (S B0) is the feasible error cap.
    stats = dict(visited=0, terminal=0, negative=0, missed=0, cutoff=0, largest=0)
    valid = []

    def rec(lev, A, B):
        stats['visited']+=1
        assert len(A)+len(lev)==d
        # P is zero on all chosen nodes and positive on all remaining nodes.
        if any(hi*B0 < -U*B for lo,hi in A):
            stats['negative']+=1
            return
        if len(A)==1:
            stats['terminal']+=1
            lo, hi = A[0]
            if lo*B0 > U*B:
                return
            # Use the sign of an individual fitted weight for *any* allowed errors.
            W = list(weights(m,lev,F(-U,S*B0), F(U,S*B0)))
            if any(v<0 for u,v in W):
                stats['missed']+=1
                return
            valid.append(lev)
            return
        j=lev[-1]+1 if lev else 1
        while True:
            t=j*j
            # P(x)(1-j²x)x^k >= 0 simultaneously for ALL next indices >= j.
            if any((ah-t*bl)*B0 < -U*B*(1+t)
                   for (_,ah),(bl,_) in zip(A,A[1:])):
                stats['cutoff']+=1
                stats['largest']=max(stats['largest'],j)
                break
            if j>100000:
                raise RuntimeError("unresolved branch",lev)
            rec(lev+(j,),step(A,j), B*(1+t))
            j+=1
    rec((),m,1)
    assert valid==[support],(d,valid)
    return min(abs(errL),abs(errU)), max(abs(errL),abs(errU)), w, stats

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args=parser.parse_args()
    out="d\tlevels\tabs_error_floor_1e-46\tabs_error_ceil_1e-46\tweight_floor_1e-16\tprefixes\tmax_first_excluded_next_level\n"
    for d,s in CANDIDATES.items():
        lo,hi,w,stats=certify(d,s)
        floor=(lo*10**46)//1
        ceil=-((-hi*10**46)//1)
        assert 0<floor<ceil<=floor+2
        rounded=[(u*10**16)//1 for u,v in w]
        assert all(i>0 and v*10**16<i+1 for i,(u,v) in zip(rounded,w))
        out+=f"{d}\t{','.join(map(str,s))}\t{floor}\t{ceil}\t{','.join(map(str,rounded))}\t{stats['visited']}\t{stats['largest']}\n"
        print(d, s, f"{float(lo):.12g}", stats)
    path=Path(__file__).resolve().parents[1]/'docs'/'resolution.tsv'
    if args.write:
        path.write_text(out,encoding='utf-8',newline='\n')
    else:
        assert out==path.read_text(encoding='utf-8')

if __name__=="__main__":
    main()
