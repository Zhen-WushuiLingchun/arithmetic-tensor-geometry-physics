# -*- coding: utf-8 -*-
import os
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1"); os.environ.setdefault("MKL_NUM_THREADS","1")
import math, numpy as np
from scipy.optimize import minimize

def build_W(B,G):
    m,n=B.shape
    return np.einsum('ad,bc->abcd',B,G).reshape(m*n,m*n)

def unpack(x,m,n,cplx):
    D=m*n
    z = x[:2*D]+1j*x[2*D:] if cplx else x
    return z[:D].reshape(m,n), z[D:].reshape(n,m)

def tauK(x,m,n,K,cplx):
    D=m*n; R=D-K
    B,G=unpack(x,m,n,cplx)
    N=np.eye(D)-build_W(B,G)
    U,s,Vh=np.linalg.svd(N)
    f=float(np.sum(s[R:]**2))
    Nt=(U[:,R:]*s[R:])@Vh[R:,:]
    T=Nt.reshape(m,n,m,n)
    gB=-2*np.einsum('abcd,bc->ad',T,np.conj(G))
    gG=-2*np.einsum('abcd,ad->bc',T,np.conj(B))
    gz=np.concatenate([gB.ravel(),gG.ravel()])
    if cplx: return f,np.concatenate([gz.real,gz.imag])
    return f,gz.real

def balance(x,m,n,cplx):
    # W invariant under B->cB, G->G/c ; rebalance norms
    B,G=unpack(x,m,n,cplx)
    c=math.sqrt(np.linalg.norm(G)/max(np.linalg.norm(B),1e-300))
    B=B*c; G=G/c
    z=np.concatenate([B.ravel(),G.ravel()])
    return np.concatenate([z.real,z.imag]) if cplx else z.real.copy()

def nrm(x,m,n,cplx):
    B,G=unpack(x,m,n,cplx); return float(np.linalg.norm(B)*np.linalg.norm(G))

def run_one(args):
    """args: (m,n,K,cplx,seed,rounds,maxiter,x0). Returns history list of (f,norm) per round and final x"""
    m,n,K,cplx,seed,rounds,maxiter,x0=args
    rng=np.random.default_rng(seed)
    D=m*n; npar=2*D*(2 if cplx else 1)
    if x0 is None:
        sc=[0.3,1.0,3.0][seed%3]
        x=sc*rng.normal(size=npar)/math.sqrt(n)
    else:
        x=np.array(x0,float)
    hist=[]; best=(np.inf,x)
    for r in range(rounds):
        res=minimize(tauK,x,args=(m,n,K,cplx),jac=True,method='L-BFGS-B',
                     options=dict(maxiter=maxiter,maxfun=2*maxiter,ftol=1e-16,gtol=1e-14,maxcor=30))
        x=balance(res.x,m,n,cplx)
        hist.append((res.fun,nrm(x,m,n,cplx)))
        if res.fun<best[0]: best=(res.fun,x.copy())
        # perturbed restart from best
        x=best[1]+1e-3*np.linalg.norm(best[1])/math.sqrt(npar)*rng.normal(size=npar)
    return best[0],nrm(best[1],m,n,cplx),hist,best[1]

def svals(x,m,n,cplx):
    B,G=unpack(x,m,n,cplx)
    return np.sort(np.linalg.svd(np.eye(m*n)-build_W(B,G),compute_uv=False))
