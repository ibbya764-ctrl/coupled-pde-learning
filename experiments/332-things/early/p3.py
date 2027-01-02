"""Pilot 3, seeds 1645-1648: the rival's best settings. python p3.py"""
import sys;sys.path.insert(0,'..')
import numpy as np
from multiprocessing import Pool
import world
from medium import Layers
V={'as it was':{},'sharp .1':dict(sharp=.1),'sharp 1':dict(sharp=1.),'keep .95':dict(keep=.95),'least .1':dict(least=.1),'least .3':dict(least=.3),'shift .05':dict(shift=.05),'shift .2':dict(shift=.2),'sharp .1 keep .95':dict(sharp=.1,keep=.95)}
def f(a):
    seed,k=a;d=world.life(seed);s=Layers(seed,**{**dict(shift=.1,floor=1e-3),**V[k]});s.live(d);return k,{n:np.mean([(lambda e:(e[4:15].mean(),e[15:].mean()))(s.copy().live(world.test(seed,n,i,d['end']))) for i in range(3)],0) for n in('apart','alike')}
if __name__=='__main__':
    with Pool(4) as p:R=p.map(f,[(s,k) for k in V for s in range(1645,1649)],chunksize=1)
    for k in V:print(k.ljust(20),' | '.join('%.3f (%.3f)'%tuple(np.mean([o[t] for a,o in R if a==k],0)) for t in('apart','alike')))
