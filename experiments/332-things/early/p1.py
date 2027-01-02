"""Pilot, seeds 1641-. How widely should places share? python p1.py touches seeds set"""
import sys;sys.path.insert(0,'..')
import numpy as np
from multiprocessing import Pool
import world
from medium import Sheet,told
T=int(sys.argv[1]);n=int(sys.argv[2]);H=dict(shift=.1,floor=1e-3);Q=dict(arm='quick',born=.1,shift=.06,pull=True)
SETS=dict(a={'told':None,'whole':dict(H,whole=True),'whole, no past':dict(Q,whole=True),'wide 40':H,'15':dict(H,steps=15),'8':dict(H,steps=8),'4':dict(H,steps=4),'8, no past':dict(Q,steps=8),'15 group .3':dict(H,steps=15,group=.3),'15 group 1':dict(H,steps=15,group=1.),'8 carry':dict(H,steps=8,carry=True)})
if __name__!='__main__' or True:
    SETS['b']={'told':None,'whole':dict(H,whole=True),'25 group 1':dict(H,steps=25,group=1.),'40 group 1':dict(H,steps=40,group=1.),'40 group 3':dict(H,steps=40,group=3.),'15 group 1 carry':dict(H,steps=15,group=1.,carry=True),'8 shift .2':dict(H,steps=8,shift=.2),'15 group 3':dict(H,steps=15,group=3.)}
A=SETS[sys.argv[3]]
def f(a):
    seed,k=a;d=world.life(seed,T);o={}
    if A[k] is None:e,m,P=told(d)
    else:s=Sheet(seed=seed,**A[k]);e=s.live(d)
    o['life']=(e[len(e)//2:].mean(),)*2
    for name in('apart','alike'):
        x=[]
        for i in range(3):q=world.test(seed,name,i,d['end'],T);e=told(q,m,P)[0] if A[k] is None else s.copy().live(q);x.append((e[4:15].mean(),e[15:].mean()))
        o[name]=np.mean(x,0)
    return k,o
if __name__=='__main__':
    with Pool(4) as p:R=p.map(f,[(s,k) for k in A for s in range(1641,1641+n)],chunksize=1)
    print(T,'touches, moments 5-15 (16-45)')
    for k in A:v=[np.mean([o[t] for a,o in R if a==k],0) for t in('life','apart','alike')];print(k.ljust(20),' | '.join(f'{x[0]:.3f} ({x[1]:.3f})' for x in v))
