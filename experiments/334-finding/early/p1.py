"""Pilot 1, seeds 1641-. What is the border worth, and does carrying the shape along help? python p1.py n set"""
import sys,time;sys.path.insert(0,'..')
import numpy as np
from multiprocessing import Pool
import world
from medium import Sheet,Layers,told
from trust import blend,wrong
from finding_1 import *
V=dict(a={'told':0,'two laws':0,'sheet':0,'border told':dict(border=True),'shape stays':dict(carried=False,keep=.8),'carried':{},'carried .98':dict(keep=.98),'carried .9':dict(keep=.9)})[sys.argv[2]]
def f(a):
    seed,k=a;d=world.life(seed);o={};m=None
    if k=='told':_,m,P=told(d)
    elif k=='two laws':S=[Layers(seed,**H)]
    elif k=='sheet':S=[Sheet(seed=seed,**H),Sheet(seed=seed,steps=4,**H)]
    else:S=[Finding(seed,**V[k])]
    if m is None:[s.live(d) for s in S]
    for n in('apart','alike','new'):
        x=[]
        for i in range(3):
            q=world.test(seed,n,i,d['end']);h=.5
            if m is not None:e=told(q,m,P)[0]
            else:
                B=[s.copy() for s in S];e=[b.live(q) for b in B][0]
                if k=='sheet':e=wrong(blend(q,B)[0],q)
                if k not in('sheet','two laws'):h=((B[0].shapes>.5)==q['thing'])[4:].mean();h=max(h,1-h)
            x.append((e[4:15].mean(),e[15:].mean(),h))
        o[n]=np.mean(x,0)
    return k,o
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:R=p.map(f,[(s,k) for k in V for s in range(1641,1641+int(sys.argv[1]))],chunksize=1)
    print('apart | alike | new: error at moments 5-15, 16-45, share of places on the right side',round(time.time()-t),'s')
    for k in V:print(k.ljust(16),' | '.join('%.3f %.3f %.2f'%tuple(np.mean([o[n] for a,o in R if a==k],0)) for n in('apart','alike','new')))
