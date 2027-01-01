"""Pilot 2, seeds 1617-1624, one law for the whole sheet. The answer without luck; does doubt tell, and what is it worth? python p2.py"""
import sys;sys.path.insert(0,'..')
import numpy as np,pandas as pd
from multiprocessing import Pool
import world
from medium import Sheet
from dream_old import *
S={'sheet':dict(shift=.1,floor=1e-3),'quick .1 .06':dict(arm='quick',born=.1,shift=.06,pull=True),'quick .05 .06':dict(arm='quick',born=.05,shift=.06,pull=True),'quick .05 .03':dict(arm='quick',born=.05,shift=.03,pull=True)}
T=16
def piece(d,i,j):return {k:v[i:j] for k,v in d.items()}
def f(a):
    seed,n=a;d=world.life(seed,T);s=Sheet(seed=seed,whole=True,**S[n]);e,X,Y=live(s,d);out=[];k=max(0,np.polyfit(X,Y,1)[0]);base=np.corrcoef(X,Y)[0,1]
    for shown in(4,8,20):
      for go in(5,15):
        for pair in world.PAIRS:
            for i in range(3):
                q,(A,B),seen,v=world.trial(seed,pair,i,d['v'][-1],shown,go,T);b=s.copy();laws=[];V=[]
                for t in range(2*shown):b.live(piece(q,t,t+1));laws.append(b.w.copy());V.append(b.V.copy())
                wa,wb=laws[shown-1],laws[-1];m=look(seen);H=[wa]*go+[wb]*go;HV=[V[shown-1]]*go+[V[-1]]*go;C=course(laws,2*go);CV=course(V,2*go);K=lambda V:[k*x for x in V]
                R={'copies':run(m,H,HV),'copies, fades':run(m,H,K(HV),True),'own course':run(m,C,CV),'own course, fades':run(m,C,K(CV),True),'average':run(m,[(wa+wb)/2]*2*go),'wrong order':run(m,[wb]*go+[wa]*go),'course backwards':run(m,C[::-1]),'told':(true(m,[A]*go+[B]*go),0)}
                for r_,(p,dd) in R.items():out.append(dict(seed=seed,arm=n,shown=shown,go=go,pair=pair,i=i,run=r_,end=wrong(p,v)[-1],doubt=np.sqrt(dd[-1].mean()/(v[-1]**2).sum(1).mean()) if np.ndim(dd) else np.nan,k=k,blink=base))
    return out
if __name__=='__main__':
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,n) for n in S for s in range(1617,1625)],chunksize=1),[]))
    pd.set_option('display.width',220);d['what']=np.where(d.pair.isin(['turn, flatten','flatten, turn']),'order matters','order is nothing')
    print(d.groupby('arm',sort=False)[['k','blink']].mean().round(3))
    for w in d.what.unique():
        for go in(5,15):print('\n',w,go,'+',go,'moments. Error at the end. 1 is an empty picture');q=d[(d.what==w)&(d.go==go)];print(q.groupby(['run','shown','arm'],sort=False).end.mean().unstack([2,1]).round(3).to_string())
    q=d[d.run.isin(['copies','own course'])];print('\ndoubt against error, rank correlation over trials');print(q.groupby(['run','go','arm'],sort=False).apply(lambda x:x.doubt.corr(x.end,method='spearman'),include_groups=False).unstack([1,2]).round(2).to_string())
