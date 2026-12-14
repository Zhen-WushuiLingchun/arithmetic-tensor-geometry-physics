# -*- coding: utf-8 -*-
import sys,time,json,numpy as np
from multiprocessing import Pool
from rb_sub1_core import *
def scan(pool,m,n,K,cplx,starts,rounds,maxiter,seed0=0):
    out=pool.map(run_one,[(m,n,K,cplx,seed0+s,rounds,maxiter,None) for s in range(starts)])
    out.sort(key=lambda o:o[0])
    return out
if __name__=="__main__":
    cases=[tuple(map(int,c.split(','))) for c in sys.argv[1].split(';')]
    Klist=sys.argv[2]  # "auto" or e.g. "11,12,13"
    starts=int(sys.argv[3]); rounds=int(sys.argv[4]); maxiter=int(sys.argv[5])
    t0=time.time()
    with Pool(24) as pool:
        for (m,n) in cases:
            D=m*n; cplx = D<=16
            Ks=range(1,D+1) if Klist=="auto" else [int(k) for k in Klist.split(',')]
            for K in Ks:
                out=scan(pool,m,n,K,cplx,starts,rounds,maxiter,seed0=1000*K)
                b=out[0]
                print(f"({m},{n}) D={D} K={K} cplx={cplx}: best={b[0]:.7g} norm={b[1]:.3g} | hist(best start)="+
                      " ".join(f"{f:.3e}@{nn:.2g}" for f,nn in b[2])+
                      " | top5="+" ".join(f"{o[0]:.6g}@{o[1]:.2g}" for o in out[:5])+f" [{time.time()-t0:.0f}s]",flush=True)
                if Klist=="auto" and b[0]>0.05 and K>1:
                    # stop after two clearly-nonzero
                    pass
