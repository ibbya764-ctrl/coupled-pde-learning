import sys;sys.path.insert(0,'.')
from awake import *
import pandas as pd,time as tm
from multiprocessing import Pool
def f(a):return [{**o,'set':str(a[3])} for o in live(a[0],a[1],a[2],**a[3])]
def show(J):
    t=tm.time()
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,J,chunksize=1),[]))
    d['stage']=pd.cut(d.k,[0,1,10,40],labels=['1','2-10','11-40']);x=d[d.season==3]
    for c in('e','right','borders'):print(c);print(x.groupby(['arm','set','history','stage'],observed=True,sort=False)[c].mean().unstack(['history','stage']).round(3).to_string())
    print('slots',d.groupby(['arm','set','history'],sort=False).slots.max().unstack().to_string());print('mean e seasons');print(d.groupby(['arm','set','history','season'],sort=False).e.mean().unstack(['history','season']).round(3).to_string());print(round(tm.time()-t),'s')
if __name__=='__main__':show([(s,h,a,q) for s in range(1601,1605) for h in('ABC','ABX') for a,q in(('whole',dict(time=10.)),('alone',dict(time=1.)),('medium',dict(time=3.)),('medium',dict(time=10.)),('medium',dict(time=3.,new=1.2)),('medium',dict(time=3.,new=1.7)),('medium',dict(time=3.,patch=24)),('medium',dict(time=3.,steps=10)))])
