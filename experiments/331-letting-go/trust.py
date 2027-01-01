"""E331. Every place holds two laws side by side: one that leans on its past, and one that looks afresh. Each makes its own picture.
Trust: whichever has lately met the touches with less surprise is believed more. Old surprises fade from the account (keep). Nobody says when the world switches."""
import numpy as np
from links import NOISE,M
from method import WIDE
def blend(d,A,keep=.8,sharp=.3,local=True):
    """A: sheets that have just lived through d. Returns the believed picture at every moment, and the trust every place has in each. local: what a place hears of surprise comes
    from around it, through the same sharing as its evidence (WIDE), else from the whole sheet"""
    n=len(d['at']);k=len(A);L=np.zeros((M,k));out=np.empty_like(A[0].pred);W=np.empty((n,M,k));T=d['at'].shape[1]
    for t in range(n):
        at=d['at'][t];w=np.exp(L-L.max(1,keepdims=True));w/=w.sum(1,keepdims=True);W[t]=w;out[t]=sum(w[:,i:i+1]*a.pred[t] for i,a in enumerate(A));e=[]
        for a in A:r=NOISE**2+a.doubt[t][at];e.append(((d['z'][t]-a.pred[t][at])**2).sum(1)/2/r+np.log(r))
        e=np.array(e).T;L=keep*L-sharp*(M*WIDE[:,at]@e if local else e.sum(0))
    return out,W
def wrong(p,d):return np.sqrt(((p-d['v'])**2).mean((1,2)))
