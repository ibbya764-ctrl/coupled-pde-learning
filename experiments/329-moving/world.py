"""E329. A world that moves.

Every place of a 16 x 16 torus holds an arrow (two numbers), as wind does. The pattern of arrows is smooth. It changes by a law:
  along, across   the whole pattern drifts, in places per moment
  turn            every arrow turns where it stands, in radians per moment
  split           never met in life: the east-west part of the arrows drifts one way along the sheet, the north-south part the other
Each moment 3% of the pattern is new, so nothing can be known for good. The sheet feels a few places, with noise.
Life is a row of stretches. In each, one or two of the first three kinds are on, forwards, at random strengths. Nobody says when a stretch ends.
"""
import numpy as np
from links import N,M,NOISE
from links import _y,_x
KINDS=('along','across','turn','split');FRESH=.97;WIDTH=1.8;LEAST,MOST=.18,.6
_k=np.minimum(np.arange(N),N-np.arange(N));_f=np.fft.fftfreq(N);_f[N//2]=0.                # the finest ripple has no direction, and stays put
def smooth(width=WIDTH):
    """square root of the covariance of a smooth pattern with this grain. Every place has variance 1"""
    g=np.maximum(np.fft.fft(np.exp(-_k**2/2/width**2)).real,1e-4);g=np.fft.ifft(g).real;g/=g[0]
    return np.linalg.cholesky(np.outer(g,g)[(_y[:,None]-_y[None])%N,(_x[:,None]-_x[None])%N]+1e-4*np.eye(M))
GRAIN=smooth()
def move(v,c):
    """The pattern one moment later. c: how much of each kind"""
    along,across,turn,split=c;u=np.empty_like(v);V=np.fft.fft2(v.reshape(N,N,2),axes=(0,1))
    for i,a in enumerate((along+split,along-split)):u[:,i]=np.fft.ifft2(V[...,i]*np.exp(-2j*np.pi*(_f[None]*a+_f[:,None]*across))).real.ravel()
    return u@np.array([[np.cos(turn),np.sin(turn)],[-np.sin(turn),np.cos(turn)]])
def usual(r):
    """a mixture of the kind met in life: one or two of three, forwards"""
    c=np.zeros(4);on=r.permutation(3)[:r.integers(1,3)];c[on]=r.uniform(LEAST,MOST,len(on));return c
def one(r,lo,hi,k=None):c=np.zeros(4);c[r.integers(3) if k is None else k]=r.uniform(lo,hi);return c
TESTS={'usual':usual,                                                  # as in life, in new amounts
       'three':lambda r:np.r_[r.uniform(.3,MOST,3),0.],                # all three at once. Never met
       'back':lambda r:one(r,-MOST,-.3),                               # one of them, backwards. Never met
       'fast':lambda r:one(r,.8,1.),                                   # one of them, faster than ever met
       'new':lambda r:one(r,.3,MOST,3)}                                # a kind never met
def unfold(v,r,stretches,touches):
    """stretches: list of (law, moments). Gives the pattern at every moment, the places touched, what is felt, and when the law changed"""
    n=sum(L for _,L in stretches);V=np.empty((n,M,2));at=np.empty((n,touches),int);z=np.empty((n,touches,2));since=np.empty(n,int);C=np.empty((n,4));t=0
    for c,L in stretches:
        for k in range(L):
            v=FRESH*move(v,c)+np.sqrt(1-FRESH**2)*(GRAIN@r.normal(0,1,(M,2)));V[t]=v;at[t]=r.permutation(M)[:touches];z[t]=v[at[t]]+r.normal(0,NOISE,(touches,2));since[t]=k;C[t]=c;t+=1
    return dict(v=V,at=at,z=z,since=since,c=C)
def life(seed,touches=16,stretches=45,law=usual):
    r=np.random.default_rng([seed,touches,329]);return unfold(GRAIN@r.normal(0,1,(M,2)),r,[(law(r),int(r.integers(30,71))) for _ in range(stretches)],touches)
def test(seed,name,number,start,touches=16,moments=45):
    """One more stretch, going on from where life ended"""
    r=np.random.default_rng([seed,touches,329,list(TESTS).index(name)+1,number]);return unfold(start,r,[(TESTS[name](r),moments)],touches)
