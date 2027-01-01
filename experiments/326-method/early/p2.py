import sys;sys.path.insert(0,'.')
from method import *
import pandas as pd
from multiprocessing import Pool
def f(a):return live(a[0],a[1],a[2],a[3])[0]
if __name__=='__main__':
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,h,a,k) for s in range(1601,1607) for k in(1,4) for h in('ABCA','OBCA','BBCA') for a in('links','quick','law','law_recent','laws')]),[]))
    d.to_csv('early/p2.csv',index=False);c=d[d.season==3]
    for k in(1,4):print('layouts per season',k);print(c[c.kinds==k].assign(stage=pd.cut(c.k,[0,1,5,10,40])).groupby(['arm','history','stage'],observed=True,sort=False).e.mean().unstack().round(3).to_string())
    print(d[d.history=='ABCA'].groupby(['kinds','arm','season'],sort=False).e.mean().unstack().round(3));print(d[d.arm=='laws'].groupby(['kinds','history','season'])[['g0','g1','g2']].mean().round(2).to_string())
    np.set_printoptions(precision=2,suppress=True);_,W,_=live(1601,'AAAA','law');print(W.mean(0)[:,0])
