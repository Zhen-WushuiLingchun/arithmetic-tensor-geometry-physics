# Task 3 check: sigma_(k)-1 for k=T(n)+1, T(n)+2 from starts at large scale
import math,numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from rb_sub1_t3 import sk, OPT
from rb_sub1_core import nrm
def j(a):
    n,k,seed=a; rng=np.random.default_rng(seed); x=rng.normal(size=4*n*n)*[1,3,10,30][seed%4]/math.sqrt(n)
    r=minimize(sk,x,args=(n,n,k,True),jac=True,method='L-BFGS-B',options=OPT)
    return math.sqrt(r.fun)-1, nrm(r.x,n,n,True)
if __name__=="__main__":
    with Pool(24) as p:
        for n in [2,3,4]:
            T=n*(n+1)//2
            for k in [T+1,T+2]:
                if k>n*n: continue
                o=sorted(p.map(j,[(n,k,s) for s in range(48)]))
                print(n,k,"min sigma-1:"," ".join(f"{a:.2e}@{b:.2g}" for a,b in o[:6]),flush=True)
