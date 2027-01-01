import sys;sys.path.insert(0,'.')
from recall import *
import pandas as pd
from multiprocessing import Pool
def f(a):return [{**o,'set':str(a[3])} for o in live(a[0],a[1],a[2],**a[3])]
def purity(x):return x.groupby('used').style.agg(lambda s:s.value_counts().max()).sum()/len(x)
if __name__=='__main__':
    J=[(s,h,a,q) for s in range(1601,1609) for h in('ABCA','OBCA') for a,q in(('law',{}),('told',{}),('ring',dict(new=1.8)),('ring',dict(new=2.5)),('ring',dict(new=4.)),('near',dict(new=2.5)),('near',dict(new=5.)),('settle',dict(fit=4.)),('settle',dict(fit=8.)),('settle',dict(fit=15.)))]
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,J,chunksize=1),[]))
    c=d[(d.season==3)&(d.k<=10)];print(c.groupby(['arm','set','history'],sort=False).e.mean().unstack().assign(gain=lambda x:x.OBCA-x.ABCA).round(3))
    print(d.groupby(['arm','set','history','season'],sort=False).e.mean().unstack().round(3).to_string());e=d[(d.k==40)&(d.season==4)].groupby(['arm','set','history'],sort=False).lessons.mean().unstack().round(1);print(e)
    print(d[d.arm!='law'].groupby(['arm','set','history','seed'],sort=False)[['used','style']].apply(purity).groupby(['arm','set','history'],sort=False).mean().unstack().round(2))
