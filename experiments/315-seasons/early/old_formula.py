"""python seasons.py out.csv first last [dt]. Is comparing alternatives better than having a fixed bar?

Life is three seasons of 30 moments. Nine things are on offer in each and every season brings fresh ones. EASY things leave
a full mark each time they are met. HARD things leave a faint one. The rest are noise, which cannot be learned at all.
In a rich season there are 3 easy and 3 hard things, in a poor one only 3 hard ones. Choice is made as in E313, from records kept by sites.
"""
import sys,time,pandas as pd,numpy as np
from multiprocessing import Pool
from functools import lru_cache
from core import *
L=8;NT=9;SEASON=30;FAINT=.3;LIVES={'rich':(6,6,6),'poor':(3,3,3),'swinging':(6,3,6)}   # learnable things per season, the last three of them hard
SMOOTH=.5;HOPE=.3;PULL=.01;FLOOR=.1;GAMMA=.9;SHARP=100.;SELF=30.;JIT=.3
PRICES=(.04,.07,.1,.13,.16,.2,.25);ROOMS=(16.,np.inf)
@lru_cache(4)
def world(seed,life):
    """things[moment] = nine journeys, the first LIVES[life][season] of them learnable. Every site used by a learnable one is kept free of noise."""
    rng=np.random.default_rng([seed,41]);out=[]
    for n in LIVES[life]:
        real=[];ban=set()
        while len(real)<n:
            p=route(rng,L,ban=ban)
            if p is None:real=[];ban=set();continue
            real.append(p);ban|=set(p.tolist())
        free=[x for x in range(NN) if x not in ban];st=[]
        while len(st)<NT-n:                                          # noise starts that have room to wander
            x=int(rng.choice(free))
            if x not in st and sum(walk(rng,x,ban) is not None for _ in range(20))>=10:st.append(x)
        out+=[real+[sure(rng,x,ban) for x in st] for _ in range(SEASON)]
    return out
def walk(rng,x,ban):
    p=[x]
    while len(p)<L:
        o=[int(j) for j in NB[:,p[-1]] if int(j) not in p and int(j) not in ban and sum(int(k) in p for k in NB[:,j])==1]
        if not o:return None
        p.append(int(rng.choice(o)))
    return np.array(p)
def sure(rng,x,ban):
    while True:
        p=walk(rng,x,ban)
        if p is not None:return p
def compete(v,rng):
    """Shares of one pool of attention. A share grows when its pull beats the pool's average."""
    u=np.full(len(v),1/len(v))
    for _ in range(100):f=SHARP*v+SELF*u+JIT*10*rng.normal(size=len(v));u=u*np.exp(.01*(f-(u*f).sum()));u/=u.sum()
    return u
class Records:
    """What each site keeps: surprise after it last fired, whether that is changing, and how long it has been quiet."""
    def __init__(s):s.err=np.full(NN,np.nan);s.prog=np.full(NN,HOPE);s.away=np.zeros(NN)
    def pull(s,x):
        e=s.err[x];grasp=np.where(np.isnan(e),1.,np.clip((.75-e)/.75,FLOOR,1));return np.abs(s.prog[x])+PULL*s.away[x]*grasp
    def hear(s,path,sur):
        """Surprise goes back from each site to the one that set it off, fading by GAMMA per step."""
        s.away+=1;s.away[path]=0;x=w=0.
        for k in range(len(path)-1,0,-1):
            if np.isnan(sur[k]):x=w=0.;continue
            x=sur[k]+GAMMA*x;w=1+GAMMA*w;i=path[k-1];new=x/w
            step=s.prog[i] if np.isnan(s.err[i]) else s.err[i]-new;s.prog[i]+=SMOOTH*(step-s.prog[i]);s.err[i]=new
def live(seed,life,room,arm,dt):
    W=world(seed,life);n=LIVES[life];C,K=naive();prm=params(use_k=0.,eta=1.5);weak=params(use_k=0.,eta=1.5*FAINT);R=Records();g=np.random.default_rng([seed,42]);got=[];noise=quiet=hard=0
    for m,things in enumerate(W):
        s=m//SEASON;x=np.array([p[0] for p in things]);v=R.pull(x);k=-1
        if arm=='random':k=int(g.integers(NT))
        elif arm=='told':k=int(np.argmax([np.nan_to_num(R.err[p[0]],nan=1.)+.02*R.away[p[0]] for p in things[:n[s]]]))
        elif arm=='weighs':
            u=compete(v,g);k=int(u.argmax()) if u.max()>=.5 else -1
        elif arm=='best_above':
            k=int(np.argmax(v+1e-6*g.random(NT))) if v.max()>.12 else -1
        else:
            c=np.nonzero(v>float(arm))[0];k=int(g.choice(c)) if len(c) else -1
        if k<0:R.away+=1;quiet+=1
        else:
            a=meet(C,K,things[k],weak if n[s]-3<=k<n[s] else prm,dt=dt);R.hear(things[k],a[2]);noise+=k>=n[s];hard+=n[s]-3<=k<n[s];squeeze(C,K,room)
        if (m+1)%6==0:got.append(np.mean([(lambda q:(q[0]-q[1])/(L-1))(meet(C.copy(),K,things[i],prm,False,dt=dt)) for i in range(n[s])]))
    return dict(seed=seed,life=life,room=room,arm=arm,score=np.mean(got),last=got[-1],noise=noise/len(W),quiet=quiet/len(W),hard=hard/len(W))
def f(a):return live(*a)
if __name__=='__main__':
    t=time.time();dt=float(sys.argv[4]) if len(sys.argv)>4 else .1;A=['random','told','weighs','best_above']+[str(p) for p in PRICES]
    with Pool(4) as p:d=pd.DataFrame(p.map(f,[(s,l,r,a,dt) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for l in LIVES for r in ROOMS for a in A],chunksize=26))
    d.to_csv(sys.argv[1],index=False);print('seconds',round(time.time()-t))
