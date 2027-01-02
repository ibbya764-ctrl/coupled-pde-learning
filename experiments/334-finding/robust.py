"""Asked after the result, on worlds 4001 on, apart only: is it the travelling, or the four guesses? python robust.py last"""
import sys,numpy as np
from multiprocessing import Pool
import world
from medium import Sheet
from finding import *
from trust import blend,wrong
from run import BEST,right
STAY=dict(carried=False,nudge=0.,slow=0.,lock=True)
V={'four, travelling':dict(BEST),'four, staying':dict(BEST,**STAY,),'four, staying, fading faster':dict(BEST,**dict(STAY),)|dict(keep=.8),'four, travelling, never varied':dict(BEST,every=10**9),'one, travelling':None,'one, staying':0}
def f(a):
    seed,k=a;d=world.life(seed);s=Finding(seed,**(BEST if V[k] is None else dict(carried=False,keep=.8))) if not V[k] else Guesses(seed,many=4,**V[k]);W=[Sheet(seed=seed,**H),Sheet(seed=seed,steps=4,**H)];[x.live(d) for x in[s]+W];o=[]
    for i in range(3):q=world.test(seed,'apart',i,d['end']);B=[x.copy() for x in W+[s]];e=[x.live(q) for x in B][-1];j=wrong(blend(q,B)[0],q);o.append((e[4:15].mean(),e[15:].mean(),j[4:15].mean(),j[15:].mean(),right(B[-1].shapes,q['thing'])[4:].mean()))
    return k,seed,np.mean(o,0)
if __name__=='__main__':
    n=range(4001,int(sys.argv[1])+1)
    with Pool(4) as p:R=p.map(f,[(s,k) for s in n for k in V],chunksize=1)
    g={k:np.array([o for a,s,o in R if a==k]) for k in V};r=np.random.default_rng(0);print(len(n),'worlds. alone 5-15, 16-45 | joined to the sheet 5-15, 16-45 | right side | joined, 5-15 and 16-45, minus four travelling')
    for k in V:
        x=g[k]-g['four, travelling'];c=lambda v:'%.3f [%.3f, %.3f]'%(v.mean(),*np.percentile(v[r.integers(len(v),size=(5000,len(v)))].mean(1),[2.5,97.5]));print(k.ljust(32),'%.3f %.3f | %.3f %.3f | %.2f'%tuple(g[k].mean(0)),'|',c(x[:,2]),c(x[:,3]))
