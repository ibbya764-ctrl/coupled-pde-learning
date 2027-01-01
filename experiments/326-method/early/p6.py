import sys;sys.path.insert(0,'.')
from method import *
import pandas as pd
from multiprocessing import Pool
def f(a):return [{**o,'set':str(a[3])} for o in live(a[0],a[1],a[2],**a[3])]
if __name__=='__main__':
    J=[(s,h,a,q) for s in range(1601,1609) for h in('ABCA','OBCA') for a,q in(('recent',{}),('kept_A',{}),('album',{}),('album',dict(beta=30.)),('album',dict(beta=10.,lately=.8)),('album',dict(beta=30.,lately=.8)),('album',dict(beta=10.,lately=.97)))]
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,J,chunksize=1),[]))
    d.to_csv('early/p6.csv',index=False);c=d[d.season==3];print(c.assign(stage=pd.cut(c.k,[0,1,5,10,20,40])).groupby(['arm','set','history','stage'],observed=True,sort=False).e.mean().unstack().round(3).to_string())
    print(d.groupby(['arm','set','history','season'],sort=False).e.mean().unstack().round(3));x=d[(d.arm=='album')&(d.set=='{}')&(d.history=='ABCA')&d.k.isin([5,10,20,40])];print(x.assign(w=x.season*100+x.k).pivot_table(index='seed',columns='w',values='use').to_string())
