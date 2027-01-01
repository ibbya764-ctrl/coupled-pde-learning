"""Does the compiled medium repeat E312? Same worlds, same order of visits, place links only, no blocking."""
import sys,time,numpy as np,pandas as pd
sys.path.insert(0,'../312-its-own-time')
from life import world,LIFE,CHECK,NT
import core
def one(a):
    seed,room=a;P=world(seed);prm=core.params(use_k=0,blocking=0);C,K=core.naive();order=np.random.default_rng([seed,14]);order.integers(NT);order=order.permutation(NT);out=[]
    for i in range(3,6):
        p=P[0,i]
        for a,b in zip(p,p[1:]):d=int(np.argmax(core.NB[:,b]==a));C[:,b]=.01*core.S;C[d,b]=.97*core.S
    for m in range(LIFE):
        core.meet(C,K,P[m,order[m%NT]],prm);core.squeeze(C,K,room)
        if m+1 in CHECK:out.append(np.mean([(lambda q:(q[0]-q[1])/7)(core.meet(C.copy(),K,P[m,i],prm,False)) for i in range(6)]))
    return out
if __name__=='__main__':
    from multiprocessing import Pool
    d=pd.read_csv('../312-its-own-time/results.csv');d['net']=(d.prepared-d['false'])/7;q=d[(d.arm=='turns')&d.kind.str.startswith('exam')]
    one((2001,np.inf));t=time.time()
    with Pool(4) as p:R=p.map(one,[(s,r) for r in(np.inf,32.) for s in range(2001,2013)])
    print('seconds',round(time.time()-t,1))
    for k,r in enumerate(('free','limited')):
        print(r,'core ',np.mean(R[12*k:12*k+12],0).round(3),'\n'+r,'numpy',q[(q.room==r)&(q.seed<2013)].groupby('moment').net.mean().to_numpy().round(3))
