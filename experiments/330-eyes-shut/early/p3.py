"""Pilot 3, seeds 1617-1624, one law for the whole sheet. Which doubt tells best when a course is relived? python p3.py"""
import sys;sys.path.insert(0,'..')
import numpy as np,pandas as pd
from multiprocessing import Pool
import world
from medium import Sheet
from dream_old import *
S={'sheet':dict(shift=.1,floor=1e-3),'quick .05 .06':dict(arm='quick',born=.05,shift=.06,pull=True)}
DOUBT={'how unsure of its law':lambda s:s.V.copy(),'... times how wrong it has lately been':lambda s:s.V*s.P.mean(),'... squared':lambda s:s.V*s.P.mean()**2}
T=16
def piece(d,i,j):return {k:v[i:j] for k,v in d.items()}
def f(a):
    seed,n,h=a;d=world.life(seed,T);s=Sheet(seed=seed,whole=True,**S[n]);e,X,Y=live(s,d,doubt=DOUBT[h]);out=[];k=max(0,np.polyfit(X,Y,1)[0]);base=np.corrcoef(X,Y)[0,1];k0=max(0,(X*(Y-Y.min()*0)).sum()/(X*X).sum())
    for shown in(4,8,20):
      for go in(5,15):
        for pair in world.PAIRS:
            for i in range(3):
                q,(A,B),seen,v=world.trial(seed,pair,i,d['v'][-1],shown,go,T);b=s.copy();laws=[];V=[]
                for t in range(2*shown):b.live(piece(q,t,t+1));laws.append(b.w.copy());V.append(DOUBT[h](b))
                m=look(seen);C=course(laws,2*go);CV=course(V,2*go)
                R={'no fading':run(m,C,CV),'fades by slope':run(m,C,[k*x for x in CV],True),'fades by ratio':run(m,C,[k0*x for x in CV],True)}
                for r_,(p,dd) in R.items():out.append(dict(seed=seed,arm=n,doubtby=h,shown=shown,go=go,run=r_,end=wrong(p,v)[-1],doubt=np.sqrt(dd[-1].mean()/(v[-1]**2).sum(1).mean()),k=k,k0=k0,blink=base))
    return out
if __name__=='__main__':
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,n,h) for n in S for h in DOUBT for s in range(1617,1625)],chunksize=1),[]))
    pd.set_option('display.width',220);print(d.groupby(['arm','doubtby'],sort=False)[['k','k0','blink']].mean().round(3))
    print(d.groupby(['arm','doubtby','run','go','shown'],sort=False).end.mean().unstack([3,4]).round(3).to_string())
    q=d[d.run=='no fading'];print('\ndoubt against error, rank correlation over trials');print(q.groupby(['arm','doubtby','go'],sort=False).apply(lambda x:x.doubt.corr(x.end,method='spearman'),include_groups=False).unstack([2]).round(2).to_string())
