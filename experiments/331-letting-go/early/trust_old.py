"""trust.py as pilot 1 used it: one trust for the whole sheet"""
import numpy as np
from links import NOISE
def blend(d,A,keep=.8,sharp=1.,start=None):
    n=len(d['at']);L=np.zeros(len(A));out=np.empty_like(A[0].pred);W=np.empty((n,len(A)))
    for t in range(n):
        at=d['at'][t];w=np.exp(L-L.max());w/=w.sum();W[t]=w;out[t]=sum(x*a.pred[t] for x,a in zip(w,A));e=[]
        for a in A:r=NOISE**2+a.doubt[t][at];e.append((((d['z'][t]-a.pred[t][at])**2).sum(1)/2/r+np.log(r)).sum())
        L=keep*L-sharp*np.array(e)
    return out,W,L
def wrong(p,d):return np.sqrt(((p-d['v'])**2).mean((1,2)))
