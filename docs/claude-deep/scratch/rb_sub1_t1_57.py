# (5,7) K=18 / K=17 from construction seeds: inspect singular values at best point; also (4,6) K=13
import sys,numpy as np
from scipy.optimize import minimize
from rb_sub1_core import tauK,nrm,balance,svals
from rb_sub1_t1seed import seedx, OPT
m,n,K=map(int,sys.argv[1:4]); S=float(sys.argv[4])
rng=np.random.default_rng(1)
x=seedx(m,n,S,S)
for r in range(6):
    res=minimize(tauK,x,args=(m,n,K,False),jac=True,method='L-BFGS-B',options=OPT)
    x=balance(res.x,m,n,False)
    s=svals(x,m,n,False)
    print(f"round {r}: tau_{K}={res.fun:.6g} norm={nrm(x,m,n,False):.3g}; smallest {K+2} sv:"," ".join(f"{v:.2e}" for v in s[:K+2]),flush=True)
    x=x*(1+1e-3*rng.normal(size=x.size))
