"""Can neighbours come to mean the same thing by left and right?

Each site is born with a private and arbitrary idea of its four neighbours: which are opposite one another (3 possible
pairings) and which way round counts as positive (hand, +1 or -1). Before life starts, waves cross the sheet.
  Pairing. The neighbour that fires first and the one that fires last in a wave are taken to be opposite. Counts decide.
  Hand.    Each site reads from a wave which way round its first two neighbours fired, in its own terms, and tells its
           neighbours that one sign. All of them saw the same wave. A site that is mostly contradicted turns its hand over.
Nobody is told a true direction. Any shared convention would do, so there are two equally good answers.
"""
import numpy as np
from numba import njit
from core import *
PAIR=np.array([[1,0,3,2],[2,3,0,1],[3,2,1,0]])                            # the three ways to pair four neighbours. 0 is the true one
CYC=np.array([[0,2,1,3],[0,1,2,3],[0,1,3,2]])                             # a way round for each pairing, with pairs opposite
PLACE=np.array([np.argsort(c) for c in CYC])
def torus():return NB
def klein():
    """The same sheet glued with a twist. Going once round in x brings you back mirrored in y. No global left exists."""
    nb=NB.copy();y,x=np.divmod(np.arange(NN),N);f=((-y)%N)
    nb[0,x==0]=(f*N+N-1)[x==0];nb[1,x==N-1]=(f*N)[x==N-1];return nb
@njit(cache=True)
def wave(NB,src,thr,dt,couple):
    """One wave from src through a strongly coupled, newborn sheet. Returns when each site fired (nan if never)."""
    n=NB.shape[1];v=np.zeros(n);w=np.zeros(n);new=np.zeros(n);T=np.full(n,np.nan)
    for q in range(int(150/dt)):
        t=q*dt
        for i in range(n):
            x=v[i];d=4*x*(1-x)*(x-thr[i])-w[i]
            for a in range(4):d+=couple/4*(v[NB[a,i]]-x)
            new[i]=x+dt*d
        if t<2:new[src]=1.
        for i in range(n):
            w[i]+=dt*.04*(v[i]-w[i]);v[i]=new[i]
            if np.isnan(T[i]) and new[i]>.5:T[i]=t
    return T
class Tongue:
    def __init__(s,rng):s.pair=rng.integers(3,size=NN);s.hand=rng.choice([-1,1],NN);s.count=np.zeros((NN,3));s.trust=np.zeros(NN)
    def turns(s):
        """TURN table for core.py: 0 on, 2 back, 1 and 3 the two sides, in each site's own terms."""
        out=np.zeros((NN,4,4),np.int64)
        for i in range(NN):
            p=PLACE[s.pair[i]]
            for a in range(4):
                for d in range(4):
                    k=(p[d]-p[OP[a]]+2)%4;out[i,a,d]=(-k)%4 if s.hand[i]<0 else k
        return out
    def hear(s,T,nb,rng,talk=True,other=None):
        """T[i] firing times of one wave. ports: the neighbour in direction d is nb[OP[d]]."""
        t=T[nb[OP]]+1e-6*rng.random((4,NN));o=t.argsort(0);first,second,last=o[0],o[1],o[3]
        for k in range(3):s.count[:,k]+=PAIR[k][first]==last
        s.pair=(s.count+1e-9*np.eye(3)[s.pair]).argmax(1)
        if not talk:return
        p=PLACE[s.pair];i=np.arange(NN);k=(p[i,second]-p[i,first])%4;sense=np.where(k==1,1,np.where(k==3,-1,0))*s.hand
        heard=sense if other is None else other;s.said=sense
        s.trust=.8*s.trust+(sense*heard[nb]).sum(0);flip=(s.trust<0)&(rng.random(NN)<.5);s.hand=np.where(flip,-s.hand,s.hand);s.trust=np.where(flip,-s.trust,s.trust)
def grow(seed,nb,waves,talk=True,shared=True):
    """The time before birth. shared=False: neighbours speak of different waves, so they have nothing in common to point at."""
    rng=np.random.default_rng([seed,51]);g=Tongue(rng);prev=None
    for _ in range(waves):
        T=wave(nb,int(rng.integers(NN)),.16+.02*rng.normal(size=NN),.1,.6)
        g.hear(T,nb,rng,talk,None if shared else (rng.choice([-1,1],NN) if prev is None else prev[rng.permutation(NN)]));prev=getattr(g,'said',None)
    return g
def agreement(g,nb):
    """Share of neighbouring sites that mean the same by left. Where the sheet is glued with a twist, the same means opposite."""
    ok=g.pair==0;same=g.hand==g.hand[nb];y,x=np.divmod(np.arange(NN),N);tw=np.zeros((4,NN),bool)
    if not (nb==NB).all():tw[0,x==0]=True;tw[1,x==N-1]=True
    return ok.mean(),(same!=tw).mean(),max((g.hand>0).mean(),(g.hand<0).mean())
if __name__=='__main__':
    import time
    t=time.time();T=wave(NB,136,np.full(NN,.16),.1,.6);print('one wave reaches',np.isfinite(T).mean(),'of sites, last at',np.nanmax(T),'seconds',round(time.time()-t,2))
    for name,nb in(('torus',torus()),('twisted',klein())):
        for w in(0,3,10,30,100,300):
            A=np.array([agreement(grow(s,nb,w),nb) for s in range(1601,1609)]);print(name,w,'waves: opposite right',A[:,0].mean().round(2),'| neighbours agree',A[:,1].round(2))
    print('no shared wave, 100:',np.array([agreement(grow(s,NB,100,shared=False),NB) for s in range(1601,1605)]).round(2)[:,1])
