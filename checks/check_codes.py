"""Chapter 8. Count flat spectra via images, compare cuts, and integrate placements."""
from itertools import product, combinations
from math import atan2, pi, sqrt, sin, cos, atan, hypot
from collections import Counter
import numpy as np
import mpmath as mp

if not __debug__:
    raise RuntimeError("Run without -O")


def edge_mask(graph):
    return [(1 << a) | (1 << b) for a,b in graph]


def select(nums, word):
    while word:
        b = word & -word
        word ^= b
        yield nums[b.bit_length()-1]


def rank2(rows):
    pivots = {}
    for v in rows:
        while v:
            k = v.bit_length()
            if k not in pivots:
                pivots[k] = v
                break
            v ^= pivots[k]
    return len(pivots)


def torus():
    n = 3
    tag = lambda x,y: x%n+n*(y%n)
    E = [(tag(x,y),tag(x+dx,y+dy)) for x,y in product(range(n),repeat=2)
         for dx,dy in ((1,0),(0,1))]
    Q = {frozenset(e):k for k,e in enumerate(E)}
    link = lambda a,b: 1<<Q[frozenset((tag(*a),tag(*b)))]
    faces = []
    for x,y in product(range(n),repeat=2):
        v = [(x,y),(x+1,y),(x+1,y+1),(x,y+1)]
        faces.append(sum(link(a,b) for a,b in zip(v,v[1:]+v[:1])))
    cycles=[sum(link((x,0),(x+1,0)) for x in range(n)),
            sum(link((0,y),(0,y+1)) for y in range(n))]
    cols = edge_mask(E)
    assert rank2(cols)==rank2(faces)==8 and rank2(faces+cycles)==10
    assert all(sum((c>>j)&1 for j,e in enumerate(E) if v in e)%2 == 0
               for c in faces+cycles for v in range(9))
    # Ground basis from solving face equations directly. Extract the four windings.
    full = (1<<len(E))-1
    flat = [v for v in range(full+1) if all((v&f).bit_count()%2==0 for f in faces)]
    hist = Counter(tuple((v&c).bit_count()%2 for c in cycles) for v in flat)
    assert len(hist)==4 and set(hist.values())=={256}
    grads = {sum((1<<i)*((v&e).bit_count()%2) for i,e in enumerate(cols))
             for v in range(512)}
    assert grads=={v for v in flat if all((v&c).bit_count()%2==0 for c in cycles)}
    # Trace out the complement of a horizontal winding, using the amplitudes
    # directly, to test both a sector and the coherent sum of two sectors.
    row = cycles[0]
    for support, expected in [(grads,4), ([v for v in flat if not (v&cycles[1]).bit_count()%2],8)]:
        partial = {}
        for v in support:
            partial.setdefault(v&~row,[]).append(v&row)
        rho = Counter((i,j) for states in partial.values() for i,j in product(states, repeat=2))
        assert len(rho)==expected and all(i==j and c*expected==len(support)
                                          for (i,j),c in rho.items())
    # Exhaustive masks tested with incremental connected components independent of elimination
    comps=[0]*(full+1)
    rank = [rank2(select(cols,S)) for S in range(full+1)]
    def branch(i,m,parts):
        if i==len(E):
            comps[m]=len(set(parts))
            return
        branch(i+1,m,parts)
        a,b=E[i]
        old,new=parts[a],parts[b]
        child=tuple(new if p==old else p for p in parts)
        branch(i+1,m|(1<<i),child)
    branch(0,0,tuple(range(9)))
    assert all(rank[s]+comps[s]==9 for s in range(full+1))
    hist = Counter(rank[s]+rank[full^s]-8 for s in range(full+1))
    # A noncontractible cycle is one connected row, not a plaquette boundary
    assert rank[cycles[0]]+rank[full^cycles[0]]-8 == 2
    print("08a  3x3 torus, 4 sectors x 256 words, row entropy 2 -> 3, all",full+1,"cuts",sorted(hist.items()))


def plane(x,y):
    E = []
    coords = list(product(x,y))
    ny = len(y)
    vx = lambda i,j:i*ny+j
    for i in range(len(x)):
        for j in range(len(y)):
            if i: E.append((vx(i-1,j),vx(i,j)))
            if j: E.append((vx(i,j-1),vx(i,j)))
    cols = edge_mask(E)
    points = np.array([np.mean([coords[u],coords[v]],axis=0) for u,v in E])
    vid = {frozenset(e):k for k,e in enumerate(E)}
    faces = []
    for i in range(len(x)-1):
        for j in range(len(y)-1):
            p = [vx(i,j),vx(i+1,j),vx(i+1,j+1),vx(i,j+1)]
            faces.append(sum(1<<vid[frozenset((a,b))] for a,b in zip(p,p[1:]+p[:1])))
    # All angular chambers of a rotating projection. Integrate each linear piece exactly
    # in terms of its endpoint sine and cosine, evaluated at double precision.
    dirs = [0.,pi]
    for a,b in combinations(points,2):
        p,q = a-b
        dirs.append(atan2(-p,q) % pi)
    directions = sorted(set(dirs))
    total = 0
    count = 0
    full = (1<<len(E))-1
    for lo,hi in zip(directions,directions[1:]):
        if hi-lo < 1e-13: continue
        mid = (lo+hi)/2
        order = points.dot([cos(mid),sin(mid)]).argsort().tolist()
        m = 0
        for i,j in zip(order,order[1:]):
            m |= 1<<i
            ent = rank2(select(cols,m))+rank2(select(cols,full^m))-(len(coords)-1)
            split = sum(bool(p&m and p&(full^m)) for p in faces)
            assert split == ent
            total += ent*(points[j]-points[i]).dot([sin(hi)-sin(lo),cos(lo)-cos(hi)])/2
            count += 1
    cell = sum(hypot(dx,dy) for dx,dy in product(np.diff(x),np.diff(y)))
    assert abs(cell-total)<5e-11
    missing = sum(sum(bool(f&(1<<i)) for f in faces)>1 for i in range(len(E)))
    print(f"08b  {len(E)} edges, {count} projected cuts, price {total:.9f}, "
          f"{missing} shared one-edge erasures lost")


def ent(w,subset):
    targets = {tuple(row[i] for i in subset) for row in w}
    others = {tuple(a for i,a in enumerate(row) if i not in subset) for row in w}
    num = len(targets)*len(others)//len(w)
    return {3**i:i for i in range(9)}[num]


def codes():
    F=range(3)
    cell = [(a,b,(a+b)%3,(a+2*b)%3) for a,b in product(F,repeat=2)]
    pair = [(a,b,a,b) for a,b in product(F,repeat=2)]
    one = [r[:3]+s[1:] for r,s in product(cell,repeat=2) if r[3]==s[0]]
    two = [r[:2]+s[2:] for r,s in product(cell,repeat=2) if r[2:]==s[:2]]
    assert set(two) == {(a,b,2*a%3,2*b%3) for a,b in product(F,repeat=2)}
    assert all(len({(r[i],r[j]) for r in cell})==9 for i,j in combinations(range(4),2))
    def test(rows,left,edges):
        n=len(rows[0])
        fail=[]
        for mask in range(1<<n):
            S={i for i in range(n) if mask>>i&1}
            p,q = sum(i<left for i in S),sum(i>=left for i in S)
            cost=min((p if a==0 else left-p)+(q if b==0 else n-left-q)+edges*(a!=b)
                     for a,b in product(range(2),repeat=2))
            val=ent(rows,S)
            assert val<=cost
            if val<cost: fail.append((sorted(S),cost,val))
        return fail
    assert not test(one,3,1)
    assert test(two,2,2)==[([0,2],2,0),([1,3],2,0)]
    errs=[]
    for m in range(16):
        cut={i for i in range(4) if m>>i&1}
        if ent(pair,cut)!=ent(cell,cut):
            errs.append(cut)
    assert errs==[{0,2},{1,3}]
    print("08c  one link saturates all 64 cuts; two links lose 2 trits on AC|BD only")


def lift():
    # Independently integrate the density of |X|+|Y| against the excess of h |Z|.
    mp.mp.dps=35
    for h in map(mp.mpf,["0.001","0.05","0.125","0.5","1","2","5"]):
        def integrand(t):
            density=2/mp.sqrt(mp.pi)*mp.exp(-t*t/4)*mp.erf(t/2)
            excess=h*mp.sqrt(2/mp.pi)*mp.exp(-t*t/(2*h*h))-t*mp.erfc(t/(mp.sqrt(2)*h))
            return mp.sqrt(2*mp.pi)*density*excess
        val = mp.quad(integrand,sorted(set([mp.mpf(0),h,1,mp.inf])))
        u = mp.sqrt(2+h*h)
        direct=8/mp.pi*(u*mp.atan(h/u)-mp.atan(h))
        assert abs(val-direct)<mp.mpf("1e-28")
        approx=4*h**3/(3*mp.pi)
        assert (1-3*h*h/5)*approx <= val <= approx
        print("08d ",float(h),float(val),float(val/h**3))


if __name__=='__main__':
    torus()
    plane([0,1,2],[0,1,2])
    plane([0,1,3],[0,2])
    plane([0,1,3,8],[0,2,5,7])
    codes()
    lift()
