"""Pilot only. Amount and kind of inner activity, at two speeds of fading."""
import sys;sys.path.insert(0,'.')
from life import *
import pandas as pd
from multiprocessing import Pool
K=(('none',0),('stir',.25),('stir',1),('waves_own',.05),('waves_own',.25),('waves_own',.5),('waves_own',1))
def f(a):return [{**o,'fade':a[3]} for o in live(*a)]
if __name__=='__main__':
    J=[(s,k,m,fa) for s in range(1601,1605) for fa in(.005,.02) for k,m in K]
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,J,chunksize=1),[]))
    d['stage']=pd.cut(d.n,[0,5,10,20,40,60,65,70,80,100,120]);print(d.groupby(['fade','kind','amount','stage'],observed=True,sort=False).e.mean().unstack().round(2).to_string());print(d[d.n.between(41,60)|d.n.between(101,120)].assign(half=lambda x:x.n>60).groupby(['fade','kind','amount','half'],sort=False)[['good','breach']].mean().unstack().round(2).to_string())
