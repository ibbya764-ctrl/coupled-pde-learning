"""python lost.py out.csv first last [dt]. What removes A's lesson during season 2 of the E317 life?

Season 1 is always the same. Season 2 is then lived in several ways, each leaving out one thing that happens there.
The lesson is the score on C1 and C2, which have A's shape in new places and are not met before the test.
"""
import sys,time,pandas as pd,numpy as np
from multiprocessing import Pool
from whole import *
WAYS={'as_E317':{},'no_conflict':dict(B='A_other'),'no_dreams':dict(dreams=False),'no_squeeze':dict(room=np.inf),'no_noise':dict(noise=0),
      'no_pattern_loss':dict(krelease=False),'patterns_held_still':dict(hold=True),'dreams_only':dict(asleep=True)}
def season(M,names,s,T,st,ban,turn,o,seeds,dt):
    C,K,R=M;g=np.random.default_rng([*seeds,1]);w=np.random.default_rng([*seeds,2]);prm=params(eta=1.5,rate=.1);sl=params(eta=1.5,rate=.1,teach=.1,vivid=1.)
    for m in range(SEASON):
        before=K.copy();things=[T[n] for n in names]+[sure(w,[x],ban) for x in st[2*s:2*s+o.get('noise',2)]];x=np.array([p[0] for p in things]);u=compete(np.append(R.pull(x),.15),g);k=int(u.argmax()) if u.max()>=.5 else len(x)
        if o.get('asleep'):k=len(x)
        if k<len(x):
            a=meet(C,K,things[k],prm,turn=turn,dt=dt);R.hear(things[k],a[2])
            if o.get('krelease') is False:K[:]=np.maximum(K,before)
        else:
            R.away+=1;b=starts(C);q=np.clip((.75-np.nan_to_num(R.err[b],nan=1.))/.75,0,1);b=b[q>0];q=q[q>0]
            if len(b) and o.get('dreams',True):dream(C,K,int(g.choice(b,p=q/q.sum())),sl,turn=turn,dt=dt)
        if o.get('hold'):K[:]=before
        squeeze(C,K,o.get('room',24.))
def go(a):
    import copy
    seed,lang,dt=a;T,st,ban=world(seed);turn=tongue(seed,lang);M=[*naive(),Records()];season(M,('A','D'),0,T,st,ban,turn,{},(seed,71),dt);prm=params(eta=1.5,rate=.1);rows=[]
    def rec(way,M):
        C,K,_=M;e=lambda n:meet(C.copy(),K.copy(),T[n],prm,False,turn=turn,dt=dt);c=[e('C1'),e('C2')];S=e('S')
        rows.append(dict(seed=seed,language=lang,way=way,lesson=np.mean([(q[0]-q[1])/(L-1) for q in c]),ready=np.mean([q[0] for q in c]),false=np.mean([q[1] for q in c]),stranger_false=S[1],A=(lambda q:(q[0]-q[1])/(L-1))(e('A')),patterns=K.sum(),places=held(C).sum()))
    rec('after season 1',M)
    for way,o in WAYS.items():
        Q=copy.deepcopy(M);season(Q,(o.get('B','B'),'D'),1,T,st,ban,turn,o,(seed,72),dt);rec(way,Q)
    return rows
if __name__=='__main__':
    t=time.time();dt=float(sys.argv[4]) if len(sys.argv)>4 else .1
    with Pool(int(sys.argv[5]) if len(sys.argv)>5 else 4) as p:d=pd.DataFrame(sum(p.map(go,[(s,l,dt) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for l in('learned','given')],chunksize=1),[]))
    d.to_csv(sys.argv[1],index=False);print('seconds',round(time.time()-t))
