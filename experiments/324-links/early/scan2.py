"""Pilot only. A fixed firing threshold against one set by each place from its own strongest link. 200 quiet steps, no contact."""
import sys;sys.path.insert(0,'.')
from links import *
import pandas as pd
from multiprocessing import Pool
def f(a):
    s,n,pq,w,kind,fade,th,j=a;R,sg,_=w;same=R[A]==R[B];tr=np.where(same,sg[A]*sg[B],0);x=quiet(pq,kind,200,s,fade=fade,th=th,jitter=j);r=likeness(x)
    return dict(lesson=n,kind=f'{kind} {th}',jitter=j,fade=fade,err=score(system('links',r,w,None),(R,sg,np.random.default_rng([s,5])),10)[:,2].mean(),inside=(r*tr)[same].mean(),wall=np.abs(r[~same]).mean())
if __name__=='__main__':
    L=[]
    for s in(1601,1602,1603,1604):
        for n in(60,20,8):
            _,pq,w=live(s,'flipped',n);L+=[(s,n,pq,w,k,fa,th,j) for k,th in(('kept',0),('none',0),('stir',0),('waves',.5),('waves',.65),('waves_own',.5),('waves_own',.65),('waves_own',.8)) for j in((.03,.1) if 'waves' in k else (0,)) for fa in(.01,.03)]
    with Pool(4) as p:d=pd.DataFrame(p.map(f,L))
    d.to_csv('early/scan2.csv',index=False);print(d.groupby(['kind','jitter','lesson','fade'],sort=False)[['err','inside','wall']].mean().unstack(['lesson','fade']).round(2).to_string())
