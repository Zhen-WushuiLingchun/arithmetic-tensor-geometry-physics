# -*- coding: utf-8 -*-
# Task 1 refinement: seed L-BFGS with the Task-2 construction (double precision, moderate scales) + perturbations
import sys, time, math, numpy as np, mpmath as mp
from multiprocessing import Pool
from scipy.optimize import minimize
from rb_sub1_core import tauK, nrm, balance, svals
from rb_sub1_t2 import construct
OPT=dict(maxiter=6000,maxfun=12000,ftol=1e-16,gtol=1e-14,maxcor=30)
def seedx(m,n,S,tb):
    mp.mp.dps=30
    B,G=construct(m,n,mp.mpf(S),tb)
    B=np.array(B.tolist(),dtype=float); G=np.array(G.tolist(),dtype=float)
    return balance(np.concatenate([B.ravel(),G.ravel()]),m,n,False)
def job(a):
    m,n,K,S,tb,eps,seed=a; rng=np.random.default_rng(seed)
    x0=seedx(m,n,S,tb); f0=tauK(x0,m,n,K,False)[0]
    x=x0*(1+eps*rng.normal(size=x0.size)) if eps>0 else x0.copy()
    best=(np.inf,x); hist=[]
    for r in range(4):
        res=minimize(tauK,x,args=(m,n,K,False),jac=True,method='L-BFGS-B',options=OPT)
        xb=balance(res.x,m,n,False); hist.append((res.fun,nrm(xb,m,n,False)))
        if res.fun<best[0]: best=(res.fun,xb)
        x=best[1]*(1+1e-3*rng.normal(size=x0.size))
    return best[0],nrm(best[1],m,n,False),f0,nrm(x0,m,n,False),hist
if __name__=="__main__":
    cases=[tuple(map(int,c.split(','))) for c in sys.argv[1].split(';')]
    Ks=[int(k) for k in sys.argv[2].split(',')]
    t0=time.time()
    with Pool(24) as pool:
        for (m,n) in cases:
            for K in Ks:
                jobs=[]
                for (S,tb) in [(3,3),(10,10),(30,30),(100,100)]:
                    for (eps,cnt) in [(0,1),(0.01,2),(0.1,3)]:
                        for s in range(cnt): jobs.append((m,n,K,S,tb,eps,s))
                out=pool.map(job,jobs)
                for j,o in zip(jobs,out):
                    print(f"({m},{n}) K={K} S={j[3]} eps={j[5]}: seed tau={o[2]:.3e}@{o[3]:.2g} -> opt {o[0]:.6g}@{o[1]:.3g}  rounds:"+" ".join(f"{f:.4g}@{q:.2g}" for f,q in o[4]),flush=True)
                print(f"  [{time.time()-t0:.0f}s]",flush=True)
