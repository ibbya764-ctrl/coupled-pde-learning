"""Pilot 4, seeds 1617-1624, one law for the whole sheet. Imagine it twice, the second time with what it came to think a little later, and trust what agrees. python p4.py"""
import sys;sys.path.insert(0,'..')
import numpy as np,pandas as pd
from multiprocessing import Pool
import world
from medium import Sheet
from dream_old import *
S={'sheet':dict(shift=.1,floor=1e-3),'quick .05 .06':dict(arm='quick',born=.05,shift=.06,pull=True)}
T=16
def piece(d,i,j):return {k:v[i:j] for k,v in d.items()}
def f(a):
    seed,n=a;d=world.life(seed,T);s=Sheet(seed=seed,whole=True,**S[n]);s.live(d);out=[]
    for shown in(4,8,20):
      for go in(5,15):
        for pair in world.PAIRS:
            for i in range(3):
                q,(A,B),seen,v=world.trial(seed,pair,i,d['v'][-1],shown,go,T);b=s.copy();laws=[]
                for t in range(2*shown):b.live(piece(q,t,t+1));laws.append(b.w.copy())
                m=look(seen);p0=run(m,course(laws,2*go))[0][-1];out.append(dict(run='once',lag=0,k=0,end=wrong(p0[None],v[-1:])[0]))
                for lag in(2,4,7):
                    later=laws[lag:]+laws[-1:]*lag;p1=run(m,course(later,2*go))[0][-1];dis=WIDE@((p0-p1)**2).sum(1);P=(p0+p1)/2;size=WIDE@(P**2).sum(1);dd=np.sqrt(dis.mean()/(v[-1]**2).sum(1).mean())
                    out.append(dict(run='later thoughts',lag=lag,k=0,end=wrong(p1[None],v[-1:])[0],doubt=dd))
                    for k in(0,.25,.5,1.):out.append(dict(run='twice',lag=lag,k=k,end=wrong((P*np.clip(1-k*dis/size,0,1)[:,None])[None],v[-1:])[0],doubt=dd,first=wrong(p0[None],v[-1:])[0]))
                for o in out:o.setdefault('shown',shown);o.setdefault('go',go);o.setdefault('arm',n)
    return out
if __name__=='__main__':
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,n) for n in S for s in range(1617,1625)],chunksize=1),[]))
    pd.set_option('display.width',220);print(d.groupby(['arm','run','lag','k','go','shown'],sort=False).end.mean().unstack([4,5]).round(3).to_string())
    q=d[(d.run=='twice')&(d.k==0)];print('\ndisagreement against error, rank correlation over trials');print(q.groupby(['arm','lag','go'],sort=False).apply(lambda x:x.doubt.corr(x.end,method='spearman'),include_groups=False).unstack([2]).round(2).to_string());print('within one length shown');print(q.groupby(['arm','lag','go','shown'],sort=False).apply(lambda x:x.doubt.corr(x.end,method='spearman'),include_groups=False).unstack([2,3]).round(2).to_string())
