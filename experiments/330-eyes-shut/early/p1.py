"""Pilot 1, seeds 1617-1624, one law for the whole sheet. python p1.py touches"""
import sys;sys.path.insert(0,'..')
import numpy as np,pandas as pd
from multiprocessing import Pool
import world
from medium import Sheet
from dream_old import *
S={'sheet':dict(shift=.1,floor=1e-3),'quick .1 .06':dict(arm='quick',born=.1,shift=.06,pull=True),'quick .05 .06':dict(arm='quick',born=.05,shift=.06,pull=True),'quick .05 .03':dict(arm='quick',born=.05,shift=.03,pull=True),'quick .03 .03':dict(arm='quick',born=.03,shift=.03,pull=True)}
T=int(sys.argv[1]) if len(sys.argv)>1 else 16
def piece(d,i,j):return {k:v[i:j] for k,v in d.items()}
def f(a):
    seed,n=a;d=world.life(seed,T);s=Sheet(seed=seed,whole=True,**S[n]);e=s.live(d);out=[]
    for shown in(8,20):
        for pair in world.PAIRS:
            for i in range(4):
                q,(A,B),seen,v=world.trial(seed,pair,i,d['v'][-1],shown,touches=T);b=s.copy();laws=[];V=[]
                for t in range(2*shown):b.live(piece(q,t,t+1));laws.append(b.w.copy());V.append(b.V.copy())
                wa,wb,Va,Vb=laws[shown-1],laws[-1],V[shown-1],V[-1];m=look(seen);c=[int(x) for x in np.round((np.arange(10)+1)*2*shown/10-1)]
                R={'order':run(m,[wa]*5+[wb]*5,[Va]*5+[Vb]*5),'order, fades':run(m,[wa]*5+[wb]*5,[Va]*5+[Vb]*5,True),'wrong order':run(m,[wb]*5+[wa]*5),'average':run(m,[(wa+wb)/2]*10),'first only':run(m,[wa]*5),'second only':run(m,[wb]*5),'own course':run(m,[laws[k] for k in c],[V[k] for k in c]),'own course, fades':run(m,[laws[k] for k in c],[V[k] for k in c],True),'told':(true(m,[A]*5+[B]*5),0),'told wrong order':(true(m,[B]*5+[A]*5),0),'still':(np.repeat(m[None],10,0),0)}
                for k,(p,dd) in R.items():
                    if len(p)==5:p=np.concatenate([p,np.repeat(p[-1:],5,0)])
                    w=wrong(p,v);out.append(dict(seed=seed,arm=n,shown=shown,pair=pair,i=i,run=k,mid=w[4],end=w[9],doubt=np.sqrt(dd[-1].mean()/(v[-1]**2).sum(1).mean()) if np.ndim(dd) else np.nan))
    return out
if __name__=='__main__':
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,n) for n in S for s in range(1617,1625)],chunksize=1),[]))
    pd.set_option('display.width',220)
    d['what']=np.where(d.pair.isin(['turn, flatten','flatten, turn']),'order matters','order is nothing')
    for w in d.what.unique():print('\n',T,'touches',w,'. Error at the end (and after the first change). 1 is an empty picture');q=d[d.what==w];print(q.groupby(['run','shown','arm'],sort=False).end.mean().unstack([1,2]).round(3).to_string());print(q[q.run.isin(['order','own course'])].groupby(['run','shown','arm'],sort=False).mid.mean().unstack([1,2]).round(3).to_string())
    q=d[d.run.isin(['order','own course'])];print('\ndoubt against error, rank correlation over trials');print(q.groupby(['run','shown','arm'],sort=False).apply(lambda x:x.doubt.corr(x.end,method='spearman'),include_groups=False).unstack([1,2]).round(2).to_string());print(q.groupby(['run','shown','arm'],sort=False).doubt.mean().unstack([1,2]).round(2).to_string())
