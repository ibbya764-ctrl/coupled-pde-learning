"""Pilot only. Scan of pattern learning rates with an earlier core. Kept for the record."""
import pandas as pd,numpy as np,time
from multiprocessing import Pool
from kin import *
def life(seed,J,rate,quiet,room,total=24,mix=False,blocking=1.,eta=1.5):
    """Same amount of practice, spread over J relatives."""
    P,rel,strange=world(seed,True,6);aw=params(eta=eta,rate=rate,blocking=blocking);sl=params(eta=eta,rate=rate,teach=rate if quiet=='replay' else 0.);C,K=naive();g=np.random.default_rng([seed,33]);o=[]
    seq=[];
    while len(seq)<total:seq+=list(g.permutation(J))
    for m in range(total):
        meet(C,K,P[seq[m]],aw);squeeze(C,K,room)
        if quiet!='none':
            s=starts(C)
            if len(s):dream(C,K,int(g.choice(s)),sl);squeeze(C,K,room)
        if m+1 in(6,12,24):
            a,b=size(C,K);o.append(dict(seed=seed,J=J,rate=rate,quiet=quiet,room=room,n=m+1,known=np.mean([score(C,K,p,aw)[0] for p in P[:J]]),relative=score(C,K,rel,aw)[0],stranger=score(C,K,strange,aw)[0],place=a,pattern=b))
    return o
def f(a):return life(*a)
if __name__=='__main__':
    t=time.time();jobs=[(s,J,r,q,R) for s in range(1601,1609) for J in(1,2,3,6) for r in(.05,.1,.2,.35) for q in('none','replay') for R in(np.inf,12.)]
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,jobs,chunksize=8),[]))
    print('seconds',round(time.time()-t))
    for c in('relative','known','pattern'):print('\n',c);print(d.groupby(['room','rate','quiet','n','J'])[c].mean().unstack(['n','J']).round(2).to_string())
