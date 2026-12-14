# -*- coding: utf-8 -*-
# Task 3: inf of single singular value sigma_(k) (k-th smallest) of I-W, square case, complex.
# objective: sigma_(k)^2 with its (generalized) gradient 2*sigma*Re(u^H dN v); L-BFGS, many starts, perturbed restarts,
# plus penalized continuation (lam*|x|^2, lam->0) to see at what norm the value is approached.
import sys, time, math, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from rb_sub1_core import build_W, unpack, nrm, balance
def sk(x,m,n,k,cplx,lam=0.0):
    D=m*n; B,G=unpack(x,m,n,cplx)
    N=np.eye(D)-build_W(B,G); U,s,Vh=np.linalg.svd(N)
    i=D-k; f=float(s[i]**2)
    Nt=s[i]*np.outer(U[:,i],Vh[i,:]); T=Nt.reshape(m,n,m,n)
    gB=-2*np.einsum('abcd,bc->ad',T,np.conj(G)); gG=-2*np.einsum('abcd,ad->bc',T,np.conj(B))
    gz=np.concatenate([gB.ravel(),gG.ravel()]); g=np.concatenate([gz.real,gz.imag]) if cplx else gz.real
    return f+lam*x@x, g+2*lam*x
OPT=dict(maxiter=4000,maxfun=8000,ftol=1e-16,gtol=1e-14,maxcor=30)
def job(a):
    n,k,seed,mode=a; m=n; cplx=True; rng=np.random.default_rng(seed); npar=4*n*n
    x=rng.normal(size=npar)/math.sqrt(n)*[0.5,1,2,4][seed%4]
    if mode=='free':
        best=(np.inf,x)
        for r in range(5):
            res=minimize(sk,x,args=(m,n,k,cplx),jac=True,method='L-BFGS-B',options=OPT)
            xb=balance(res.x,m,n,cplx)
            if res.fun<best[0]: best=(res.fun,xb)
            x=best[1]+1e-2*np.linalg.norm(best[1])/math.sqrt(npar)*rng.normal(size=npar)
        return [(math.sqrt(max(best[0],0)),nrm(best[1],m,n,cplx))]
    out=[]
    for lam in [10.0**(-j) for j in range(1,11)]:
        res=minimize(sk,x,args=(m,n,k,cplx,lam),jac=True,method='L-BFGS-B',options=OPT); x=res.x
        out.append((math.sqrt(sk(x,m,n,k,cplx)[0]),nrm(x,m,n,cplx)))
    return out
if __name__=="__main__":
    t0=time.time()
    with Pool(24) as pool:
        for n in [2,3,4]:
            T=n*(n+1)//2
            for k in range(T-1,T+3):
                fr=pool.map(job,[(n,k,s,'free') for s in range(48)]); fr=sorted(r[0] for r in fr)
                pe=pool.map(job,[(n,k,1000+s,'pen') for s in range(24)]); pe.sort(key=lambda o:o[-1][0])
                print(f"n={n} k={k}: free best sigma={fr[0][0]:.6g}@{fr[0][1]:.3g}; next: "+" ".join(f"{v:.5g}@{q:.2g}" for v,q in fr[1:6]),flush=True)
                print("    penalized path (lam=1e-1..1e-10) best: "+" ".join(f"{v:.5g}@{q:.3g}" for v,q in pe[0])+f"   [{time.time()-t0:.0f}s]",flush=True)
