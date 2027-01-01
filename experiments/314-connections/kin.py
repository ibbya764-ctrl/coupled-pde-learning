"""Several journeys that secretly share a shape (kin), or do not (strangers). Library used by pilot.py and run.py."""
import numpy as np
from core import *
L=8;J=6;ROUNDS=8
def world(seed,kin,J=J):
    """J journeys, plus one new relative and one new stranger that are never practised. None share a site."""
    rng=np.random.default_rng([seed,31,int(kin)])
    while True:
        base=route(rng,L);ban=set(base.tolist());P=[base];ok=True
        for i in range(1,J+2):
            q=moved(rng,base if kin or i==J else route(rng,L),ban) if i<J+1 else moved(rng,route(rng,L),ban)
            if q is None:ok=False;break
            P.append(q);ban|=set(q.tolist())
        if ok:return P[:J],P[J],P[J+1]
def score(C,K,p,prm,**k):a=meet(C.copy(),K.copy(),p,prm,False,**k);return (a[0]-a[1])/(L-1),a[0],a[1]
def live_kin(seed,kin,room,rounds=ROUNDS,quiet='none',J=J,dt=.1,log=(),**kw):
    """Takes turns over J journeys. Quiet: after each journey one start found in the medium itself fires alone."""
    P,rel,strange=world(seed,kin,J);awake=params(**{**kw,'teach':0.,'prune':0.});asleep=params(**kw);C,K=naive();g=np.random.default_rng([seed,32]);out=[]
    for r in range(rounds):
        for i in g.permutation(J):
            meet(C,K,P[i],awake,dt=dt);squeeze(C,K,room)
            if quiet=='replay':
                s=starts(C)
                if len(s):dream(C,K,int(g.choice(s)),asleep,dt=dt);squeeze(C,K,room)
        if r+1 in log or r+1==rounds:
            a,b=size(C,K);out.append(dict(round=r+1,known=np.mean([score(C,K,p,awake,dt=dt)[0] for p in P]),relative=score(C,K,rel,awake,dt=dt)[0],stranger=score(C,K,strange,awake,dt=dt)[0],place=a,pattern=b,holders=int((K>.3).sum())))
    return out
