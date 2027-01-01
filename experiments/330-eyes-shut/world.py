"""E330. The world of E329, with one change at a time.

Every place holds an arrow. The pattern changes by a law:
  along, across   the whole pattern drifts, in places per moment
  turn            every arrow turns where it stands, in radians per moment
  flatten         the east-west part of every arrow fades, by this share per moment (as a power of e)
Turning and then flattening is not the same as flattening and then turning. The other pairs come out the same in either order.
Life is a row of stretches with exactly one kind on, forwards. No two are ever on together.
"""
import numpy as np
from links import N,M,NOISE
from links import _y,_x
KINDS=('along','across','turn','flatten');FRESH=.97;WIDTH=1.8;LEAST,MOST=.18,.6
_k=np.minimum(np.arange(N),N-np.arange(N));_f=np.fft.fftfreq(N);_f[N//2]=0.
def smooth(width=WIDTH):
    """square root of the covariance of a smooth pattern with this grain. Every place has variance 1"""
    g=np.maximum(np.fft.fft(np.exp(-_k**2/2/width**2)).real,1e-4);g=np.fft.ifft(g).real;g/=g[0]
    return np.linalg.cholesky(np.outer(g,g)[(_y[:,None]-_y[None])%N,(_x[:,None]-_x[None])%N]+1e-4*np.eye(M))
GRAIN=smooth()
def move(v,c):
    """The pattern one moment later. c: how much of each kind"""
    along,across,turn,flat=c;V=np.fft.fft2(v.reshape(N,N,2),axes=(0,1))*np.exp(-2j*np.pi*(_f[None]*along+_f[:,None]*across))[...,None]
    u=np.fft.ifft2(V,axes=(0,1)).real.reshape(M,2)@np.array([[np.cos(turn),np.sin(turn)],[-np.sin(turn),np.cos(turn)]]);return u*np.array([np.exp(-flat),1.])
def only(k,a):c=np.zeros(4);c[k]=a;return c
def usual(r):return only(r.integers(4),r.uniform(LEAST,MOST))
def unfold(v,r,stretches,touches):
    """stretches: list of (law, moments). Gives the pattern at every moment, the places touched, what is felt, and when the law changed"""
    n=sum(L for _,L in stretches);V=np.empty((n,M,2));at=np.empty((n,touches),int);z=np.empty((n,touches,2));since=np.empty(n,int);C=np.empty((n,4));t=0
    for c,L in stretches:
        for k in range(L):
            v=FRESH*move(v,c)+np.sqrt(1-FRESH**2)*(GRAIN@r.normal(0,1,(M,2)));V[t]=v;at[t]=r.permutation(M)[:touches];z[t]=v[at[t]]+r.normal(0,NOISE,(touches,2));since[t]=k;C[t]=c;t+=1
    return dict(v=V,at=at,z=z,since=since,c=C)
def life(seed,touches=16,stretches=45):
    r=np.random.default_rng([seed,touches,330]);return unfold(GRAIN@r.normal(0,1,(M,2)),r,[(usual(r),int(r.integers(30,71))) for _ in range(stretches)],touches)
PAIRS={'turn, flatten':(2,3),'flatten, turn':(3,2),'drift, turn':(0,2),'drift, flatten':(1,3)}
def trial(seed,pair,number,start,shown,run=5,touches=16):
    """Shown one change and then the other, 'shown' moments each. Then a new pattern, seen once, whole and blurred, which goes through both, 'run' moments each.
    Nothing new is added to that pattern, so the answer is what the two changes do to it, and no luck"""
    r=np.random.default_rng([seed,touches,330,list(PAIRS).index(pair)+1,number,shown]);a,b=(only(k,r.uniform(.25,.45)) for k in PAIRS[pair]);d=unfold(start,r,[(a,shown),(b,shown)],touches)
    v=GRAIN@r.normal(0,1,(M,2));seen=v+r.normal(0,NOISE,v.shape);out=[]
    for c in [a]*run+[b]*run:v=FRESH*move(v,c);out.append(v)
    return d,(a,b),seen,np.array(out)
