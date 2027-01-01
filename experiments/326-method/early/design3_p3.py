import sys;sys.path.insert(0,'.')
from method import *
import pandas as pd
from multiprocessing import Pool
HS=('ABCA','OBCA','AACA')
def f(a):return [{**o,'margin':a[3]} for o in live(a[0],a[1],a[2],margin=a[3],kinds=a[4])] if a[4]==4 else [{**o,'margin':a[3],'arm':o['arm']+' 1kind'} for o in live(a[0],a[1],a[2],margin=a[3],kinds=1)]
if __name__=='__main__':
    J=[(s,h,a,mg,kd) for s in range(1601,1609) for h in HS for a,mg,kd in(('links',0,4),('law',0,4),('recent',0,4),('kept_A',0,4),('laws',.01,4),('laws',.02,4),('laws',.04,4),('laws',.02,1),('law',0,1))]
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,J,chunksize=2),[]))
    d.to_csv('early/p3.csv',index=False);c=d[d.season==3];print(c.assign(stage=pd.cut(c.k,[0,1,5,10,40])).groupby(['arm','margin','history','stage'],observed=True,sort=False).e.mean().unstack().round(3).to_string())
    print(d[d.history=='ABCA'].groupby(['arm','margin','season'],sort=False)[['e','stored']].mean().unstack().round(2))
    x=d[(d.arm=='laws')&(d.margin==.02)&(d.history=='ABCA')];print(x[x.k.isin([10,20,30,40])].pivot_table(index='seed',columns=['season','k'],values='use'))
