"""python run.py out.csv first last [dt]. Practise six relatives (E314, awake, 24 journeys), then meet twelve new ones."""
import sys,time,pandas as pd,numpy as np
from multiprocessing import Pool
from language import *
from kin import world,L
ARMS={'given':None,'private':(0,True,True),'pairs_only':(300,False,True),'no_shared_event':(300,True,False),'waves_10':(10,True,True),'waves_30':(30,True,True),'waves_100':(100,True,True),'waves_300':(300,True,True),'waves_1000':(1000,True,True)}
def f(a):
    seed,arm,dt=a
    if ARMS[arm] is None:g=Tongue(np.random.default_rng(0));g.pair[:]=0;g.hand[:]=1;turn=TURN
    else:w,talk,shared=ARMS[arm];g=grow(seed,NB,w,talk,shared);turn=g.turns()
    P,_,_=world(seed,True,6);rng=np.random.default_rng([seed,52]);ban=set(np.concatenate(P).tolist());prm=params(eta=1.5,rate=.1);C,K=naive();seq=[]
    while len(seq)<24:seq+=list(rng.permutation(6))
    for i in seq:meet(C,K,P[i],prm,turn=turn,dt=dt)
    s=lambda p:(lambda a:(a[0]-a[1])/(L-1))(meet(C.copy(),K.copy(),p,prm,False,turn=turn,dt=dt))
    ok,same,big=agreement(g,NB);rows=[];major=np.sign(np.mean([g.hand[p].mean() for p in P])) or 1
    for k in range(24):
        new=moved(rng,P[0],ban,flip=k>=12);h=g.hand[new]*major
        rows.append(dict(seed=seed,arm=arm,what='relative' if k<12 else 'mirrored',score=s(new),own_dialect=(h>0).mean(),pairs=ok,agree=same,biggest=big))
    rows.append(dict(seed=seed,arm=arm,what='known',score=np.mean([s(p) for p in P]),own_dialect=1.,pairs=ok,agree=same,biggest=big));return rows
def t(a):
    """How far agreement can go on the plain sheet and on one glued with a twist."""
    seed,name,w=a;nb=torus() if name=='plain' else klein();return dict(seed=seed,arm=name,what='agreement',waves=w,agree=agreement(grow(seed,nb,w),nb)[1])
if __name__=='__main__':
    z=time.time();S=range(int(sys.argv[2]),int(sys.argv[3])+1);dt=float(sys.argv[4]) if len(sys.argv)>4 else .1
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,a,dt) for s in S for a in ARMS],chunksize=3),[]));e=pd.DataFrame(p.map(t,[(s,n,w) for s in S for n in('plain','twisted') for w in(100,1000)],chunksize=2))
    pd.concat([d,e]).to_csv(sys.argv[1],index=False);print('seconds',round(time.time()-z))
