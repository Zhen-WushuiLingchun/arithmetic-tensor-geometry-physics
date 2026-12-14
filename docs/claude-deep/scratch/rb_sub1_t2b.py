# print the O(1) singular values (between 1e-1 and 1e1) of the Task-2 construction, two scale settings
import mpmath as mp
from rb_sub1_t2 import run
from multiprocessing import Pool
if __name__=="__main__":
    cs=[(2,3),(3,4),(3,5),(4,5),(4,6),(4,7),(5,7),(5,8),(6,8),(6,9),(7,10),(2,4),(2,5),(3,6)]
    jobs=[(m,n,mp.mpf(10)**e,10**e) for (m,n) in cs for e in (3,8)]
    with Pool(24) as p:
        for r in p.map(run,jobs):
            m,n,S,tb,big,dps,sv,lg,dt=r
            cnt=sum(1 for x in lg if x< -1)
            mid=[s for s,x in zip(sv,lg) if -1<=x<=1]
            nxt=sv[cnt]
            print(f"({m},{n}) S=1e{round(float(mp.log10(S)))}: #sv<0.1 = {cnt}; largest of those log10={lg[cnt-1]:.1f}; next sv = {nxt}; O(1) svs: {mid}")
