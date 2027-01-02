"""Pilot 4, seeds 1645-1648: the same worlds, for the sheet. With and without a past, and with a fresh look as a third. python p4.py"""
import sys;sys.path.insert(0,'..')
import numpy as np
from multiprocessing import Pool
import world
from medium import Sheet
from trust import blend,wrong
H=dict(shift=.1,floor=1e-3);Q=dict(arm='quick',born=.1,shift=.06,pull=True);A={'whole':dict(H,whole=True),'wide':H,'narrow':dict(H,steps=4),'fresh wide':Q,'fresh narrow':dict(Q,steps=4),'fresh 8':dict(Q,steps=8)}
B_={'sheet (wide, narrow)':('wide','narrow'),'no past (fresh wide, fresh narrow)':('fresh wide','fresh narrow'),'sheet + fresh narrow':('wide','narrow','fresh narrow'),'sheet + fresh 8':('wide','narrow','fresh 8'),'all four':('wide','narrow','fresh wide','fresh narrow')}
def f(a):
    seed,half=a;d=world.life(seed);S={k:Sheet(seed=seed,**o) for k,o in A.items()};[s.live(d) for s in S.values()];R={}
    for n in('apart','alike','new'):
        for i in range(3):
            q=world.test(seed,n,i,d['end']);B={k:s.copy() for k,s in S.items()};E={k:b.live(q) for k,b in B.items()}
            for k,w in B_.items():E[k]=wrong(blend(q,[B[x] for x in w])[0],q)
            for k,e in E.items():R.setdefault((k,n),[]).append((e[4:15].mean(),e[15:].mean()))
    return {k:np.mean(v,0) for k,v in R.items()}
if __name__=='__main__':
    with Pool(4) as p:R=p.map(f,[(s,0) for s in range(1645,1649)],chunksize=1)
    for k in dict.fromkeys(a for a,_ in R[0]):print(k.ljust(38),' | '.join('%.3f (%.3f)'%tuple(np.mean([r[k,t] for r in R],0)) for t in('apart','alike','new')))
