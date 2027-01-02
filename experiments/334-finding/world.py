"""E332. Two things moving at once.

The arrows, the grain and the three kinds of change are those of E329. But now something lies on top of something else. The thing has a shape, an irregular patch over about 40% of the
sheet. It carries its own pattern, and moves by its own law: if its pattern drifts, its shape drifts with it, covering and uncovering what is below. The ground below has another law.
Nobody tells the sheet that there are two, where the border is, or when either law changes.
"""
import numpy as np
from links import N,M,NOISE
from links import _y,_x
KINDS=('along','across','turn','split');FRESH=.97;WIDTH=1.8;LEAST,MOST=.18,.6
_k=np.minimum(np.arange(N),N-np.arange(N));_f=np.fft.fftfreq(N);_f[N//2]=0.
def smooth(width=WIDTH):
    g=np.maximum(np.fft.fft(np.exp(-_k**2/2/width**2)).real,1e-4);g=np.fft.ifft(g).real;g/=g[0]
    return np.linalg.cholesky(np.outer(g,g)[(_y[:,None]-_y[None])%N,(_x[:,None]-_x[None])%N]+1e-4*np.eye(M))
GRAIN=smooth();SHAPE=smooth(3.2)
def move(v,c):
    along,across,turn,split=c;u=np.empty_like(v);V=np.fft.fft2(v.reshape(N,N,2),axes=(0,1))
    for i,a in enumerate((along+split,along-split)):u[:,i]=np.fft.ifft2(V[...,i]*np.exp(-2j*np.pi*(_f[None]*a+_f[:,None]*across))).real.ravel()
    return u@np.array([[np.cos(turn),np.sin(turn)],[-np.sin(turn),np.cos(turn)]])
def usual(r):c=np.zeros(4);on=r.permutation(3)[:r.integers(1,3)];c[on]=r.uniform(LEAST,MOST,len(on));return c
def where(h,gone):
    """the shape h, moved by 'gone' places"""
    return move(np.c_[h,h],[gone[0],gone[1],0,0])[:,0]>0
def unfold(r,stretches,touches,things=2,start=None):
    """stretches: list of (law of the thing, law of the ground, moments)"""
    n=sum(L for *_,L in stretches);V=np.empty((n,M,2));at=np.empty((n,touches),int);z=np.empty((n,touches,2));since=np.empty(n,int);K=np.zeros((n,M),bool);C=np.empty((n,2,4));t=0
    if start is None:h=SHAPE@r.normal(0,1,M);start=dict(f=GRAIN@r.normal(0,1,(M,2)),g=GRAIN@r.normal(0,1,(M,2)),h=h-np.quantile(h,.6),gone=np.zeros(2))
    f,g,h,gone=start['f'],start['g'],start['h'],start['gone'].copy();a=np.sqrt(1-FRESH**2)
    for cf,cg,L in stretches:
        for k in range(L):
            f=FRESH*move(f,cf)+a*(GRAIN@r.normal(0,1,(M,2)));g=FRESH*move(g,cg)+a*(GRAIN@r.normal(0,1,(M,2)));gone+=cf[:2];K[t]=where(h,gone) if things==2 else False
            V[t]=np.where(K[t][:,None],f,g);at[t]=r.permutation(M)[:touches];z[t]=V[t][at[t]]+r.normal(0,NOISE,(touches,2));since[t]=k;C[t]=cf,cg;t+=1
    return dict(v=V,at=at,z=z,since=since,thing=K,c=C,end=dict(f=f,g=g,h=h,gone=gone))
def life(seed,touches=32,stretches=30,things=2):r=np.random.default_rng([seed,touches,332]);return unfold(r,[(usual(r),usual(r),int(r.integers(30,61))) for _ in range(stretches)],touches,things)
def strong(r):c=np.zeros(4);on=r.permutation(3)[:r.integers(1,3)];c[on]=r.uniform(.3,MOST,len(on));return c
def test(seed,name,number,start,touches=32,moments=45,things=2):
    """apart: the two have laws that share no kind, where that is possible. alike: one law for both. new: the thing moves in a way never met"""
    r=np.random.default_rng([seed,touches,332,dict(apart=1,alike=2,new=3)[name],number]);a=strong(r);b=strong(r)
    while name=='apart' and (a*b).sum()>0:a,b=strong(r),strong(r)
    if name=='new':a=np.array([0,0,0,r.uniform(.3,MOST)])
    return unfold(r,[(a,a if name=='alike' else b,moments)],touches,things,start)
