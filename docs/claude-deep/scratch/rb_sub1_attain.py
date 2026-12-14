# -*- coding: utf-8 -*-
# penalized continuation: min tau_K + lam*|x|^2, lam decreasing; report (tau, |B||G|) per lam
import sys, time, math, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from rb_sub1_core import tauK, nrm, balance
LAMS=[10.0**(-k) for k in range(1,11)]
def pen(x,m,n,K,cplx,lam):
    f,g=tauK(x,m,n,K,cplx); return f+lam*x@x, g+2*lam*x
def path(args):
    m,n,K,cplx,seed,maxiter=args
    rng=np.random.default_rng(seed); D=m*n; npar=2*D*(2 if cplx else 1)
    x=rng.normal(size=npar)/math.sqrt(n)*[0.5,1.0,2.0][seed%3]
    out=[]
    for lam in LAMS:
        r=minimize(pen,x,args=(m,n,K,cplx,lam),jac=True,method='L-BFGS-B',options=dict(maxiter=maxiter,maxfun=2*maxiter,ftol=1e-16,gtol=1e-14,maxcor=30))
        x=r.x; f,_=tauK(x,m,n,K,cplx); out.append((f,nrm(x,m,n,cplx)))
    # final unpenalized polish
    r=minimize(tauK,x,args=(m,n,K,cplx),jac=True,method='L-BFGS-B',options=dict(maxiter=maxiter,maxfun=2*maxiter,ftol=1e-16,gtol=1e-14,maxcor=30))
    out.append((r.fun,nrm(r.x,m,n,cplx)))
    return out
if __name__=="__main__":
    cases=[tuple(map(int,c.split(','))) for c in sys.argv[1].split(';')]
    Kspec=sys.argv[2]; starts=int(sys.argv[3]); maxiter=int(sys.argv[4])
    forcereal = len(sys.argv)>5 and sys.argv[5]=='real'
    t0=time.time()
    with Pool(24) as pool:
        for (m,n) in cases:
            D=m*n; cplx=(D<=16) and not forcereal
            if Kspec.startswith('from'):  # fromK0 -> K0..D
                Ks=range(int(Kspec[4:].split(':')[0]) if ':' not in Kspec else int(Kspec[4:].split(':')[0]), D+1)
            else: Ks=[int(k) for k in Kspec.split(',')]
            for K in Ks:
                outs=pool.map(path,[(m,n,K,cplx,7919*K+s,maxiter) for s in range(starts)])
                outs.sort(key=lambda o:o[-2][0])
                b=outs[0]
                print(f"({m},{n}) K={K} cplx={cplx} best path tau@norm per lam=1e-1..1e-10, then unpen:", flush=True)
                print("    "+"  ".join(f"{f:.9g}@{nn:.3g}" for f,nn in b),flush=True)
                print("    min over starts at lam=1e-10: "+" ".join(f"{o[-2][0]:.9g}" for o in outs[:6])+f"  [{time.time()-t0:.0f}s]",flush=True)
