"""Pilot 2, seeds 1641-. Trust between sharing widely and sharing narrowly, and a rival that knows there are two. python p2.py touches seeds"""
import sys;sys.path.insert(0,'..')
import numpy as np
from multiprocessing import Pool
import world
from medium import Sheet,told,Layers
from trust import blend,wrong
T=int(sys.argv[1]);n=int(sys.argv[2]);H=dict(shift=.1,floor=1e-3);Q=dict(arm='quick',born=.1,shift=.06,pull=True)
A={'whole':dict(H,whole=True),'wide':H,'narrow 8':dict(H,steps=8),'narrow 4':dict(H,steps=4),'fresh 8':dict(Q,steps=8),'group 1':dict(H,steps=15,group=1.),'group 3':dict(H,steps=15,group=3.)}
def f(a):
    seed,part=a;d=world.life(seed,T);o={};res={}
    if part==0:S={'layers':Layers(seed,**H)}
    elif part==1:S={k:Sheet(seed=seed,**A[k]) for k in A if 'group' not in k}
    else:S={k:Sheet(seed=seed,**A[k]) for k in A if 'group' in k}
    for s in S.values():s.live(d)
    if part==0:_,m,P=told(d)
    for name in('apart','alike'):
        for i in range(3):
            q=world.test(seed,name,i,d['end'],T);B={k:s.copy() for k,s in S.items()};E={k:b.live(q) for k,b in B.items()}
            if part==0:E['told']=told(q,m,P)[0]
            if part==1:
                for nm,ks in {'trust wide, 8':('wide','narrow 8'),'trust wide, 4':('wide','narrow 4'),'trust whole, 4':('whole','narrow 4'),'trust wide, 8, 4':('wide','narrow 8','narrow 4'),'trust wide, 8, fresh':('wide','narrow 8','fresh 8')}.items():E[nm]=wrong(blend(q,[B[k] for k in ks])[0],q)
            for k,e in E.items():res.setdefault((k,name),[]).append((e[4:15].mean(),e[15:].mean()))
    return {k:np.mean(v,0) for k,v in res.items()}
if __name__=='__main__':
    with Pool(4) as p:R=p.map(f,[(s,j) for j in(1,2,0) for s in range(1641,1641+n)],chunksize=1)
    print(T,'touches, moments 5-15 (16-45): apart | alike')
    for k in dict.fromkeys(k for r in R for k,_ in r):v=[np.mean([r[k,t] for r in R if (k,t) in r],0) for t in('apart','alike')];print(k.ljust(22),' | '.join(f'{x[0]:.3f} ({x[1]:.3f})' for x in v))
