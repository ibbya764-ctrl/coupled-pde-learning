"""Pilot 2, seeds 1641-: how to keep a shape through a switch. Over the second half of a life. python p2.py n set"""
import sys,time;sys.path.insert(0,'..')
import numpy as np,world
from multiprocessing import Pool
from finding_2 import *
B=dict(keep=.98)
V=dict(a={'keep .98':B,'cap 2':dict(B,cap=2.),'own .3':dict(B,own=.3),'own .1':dict(B,own=.1),'sharp .1':dict(B,sharp=.1),'pull .1':dict(B,pull=.1),'pull .3':dict(B,pull=.3),'most 8':dict(B,most=8.),'own .3 pull .1 cap 2':dict(B,own=.3,pull=.1,cap=2.)},
b={})
V=V[sys.argv[2]] if sys.argv[2] in V else {a:dict(eval('dict('+a+')')) for a in sys.argv[2:]}
def f(a):
    seed,k=a;d=world.life(seed,stretches=20);s=(Guesses if 'many' in V[k] else Finding)(seed,**V[k]);e=s.live(d);n=len(e)//3;h=((s.shapes>.5)==d['thing']).mean(1)[n:];w=np.array([max(x.mean(),1-x.mean()) for x in np.array_split(h,20)]);i=d['since'][n:]
    return k,(e[n:].mean(),w.mean(),e[n:][(i>=4)&(i<15)].mean(),e[n:][i>=15].mean(),np.mean(np.diff(np.sign(h-.5))!=0)*len(h))
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:R=p.map(f,[(s,k) for k in V for s in range(1641,1641+int(sys.argv[1]))],chunksize=1)
    print('error, share on the right side, error at 5-15, later, times the two swapped',round(time.time()-t),'s')
    for k in V:print(k.ljust(44),'%.3f  %.2f  %.3f  %.3f  %.0f'%tuple(np.mean([o for a,o in R if a==k],0)))
