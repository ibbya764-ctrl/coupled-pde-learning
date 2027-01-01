import sys;sys.path.insert(0,'.')
from method import *
import pandas as pd
from multiprocessing import Pool
def f(a):return [{**o,'enough':a[3]} for o in live(a[0],a[1],a[2],**(dict(enough=a[3]) if a[3] else {}))]
if __name__=='__main__':
    J=[(s,h,a,q) for s in range(1601,1607) for h in('ABCA','OBCA') for a,q in(('law',0),('kept_A',0),('laws',.1),('laws',.2),('laws',.4),('no_guard',.2))]
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,J,chunksize=1),[]))
    d.to_csv('early/p4.csv',index=False);c=d[d.season==3];print(c.assign(stage=pd.cut(c.k,[0,1,5,10,40])).groupby(['arm','enough','history','stage'],observed=True,sort=False).e.mean().unstack().round(3).to_string())
    print(d[(d.k==40)].groupby(['arm','enough','history','season'],sort=False).stored.mean().unstack().round(1));print(d.groupby(['arm','enough','history','season'],sort=False).e.mean().unstack().round(3))
    x=d[(d.arm=='laws')&(d.enough==.2)&(d.history=='ABCA')&d.k.isin([5,20,40])];print(x.assign(w=x.season*100+x.k).pivot_table(index='seed',columns='w',values='use').to_string())
