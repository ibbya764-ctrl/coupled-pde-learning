import sys;sys.path.insert(0,'.')
from method import *
import pandas as pd
from multiprocessing import Pool
def f(a):return live(a[0],a[1],a[2])[0]
if __name__=='__main__':
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,h,a) for s in range(1601,1605) for h in('ABCA','OBCA','BBCA') for a in('links','law','laws')]),[]))
    d['stage']=pd.cut(d.k,[0,1,3,6,10,20,40]);print(d.groupby(['arm','history','season','stage'],observed=True,sort=False).e.mean().unstack().round(3).to_string());print(d[d.arm=='laws'].groupby(['history','season'])[['g0','g1','g2']].mean().round(2))
    _,W,_=live(1601,'AAAA','law');np.set_printoptions(precision=2,suppress=True);print(W.mean(0)[:,0]);_,W,_=live(1601,'BBBB','law');print(W.mean(0)[:,0])
