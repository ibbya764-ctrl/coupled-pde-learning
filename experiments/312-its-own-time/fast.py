"""Post hoc control. Is the inner clock better than simply learning faster everywhere? python fast.py > fast.txt"""
import life,numpy as np,pandas as pd
from multiprocessing import Pool
BOOST={'plain':1.,'clock':1.,'always x1.5':1.5,'always x2':2.}
life.ARMS={k:('worth',int(k=='clock'),0,0) for k in BOOST}
class W(life.World):
    def __init__(s,C,dt,clock=None,room=None):
        super().__init__(C,dt,clock,room);n=len(C)//(2*len(BOOST));s.boost=np.ones(len(C)) if clock is None else np.tile(np.repeat(list(BOOST.values()),n),2)
    def strengthen(s,b,i,ev):super().strengthen(b,i,ev*s.boost[b][:,None])
life.World=W
if __name__=='__main__':
    S=list(range(2001,2017))
    with Pool(4) as p:R=sum(p.map(life.job,[(S[i:i+4],.1) for i in range(0,16,4)]),[])
    d=pd.DataFrame(R,columns='arm room seed moment kind thing prepared false error held changes'.split());d['net']=(d.prepared-d['false'])/7;x=d[d.kind.str.startswith('exam')]
    for r in ('free','limited'):
        q=x[x.room==r];t=q.groupby(['arm','moment']).net.mean().unstack().reindex(BOOST);u=q.groupby(['arm','seed']).net.mean().unstack();t['whole life']=u.mean(1);print('\nROOM',r);print(t.round(2).to_string())
        for a in ('always x1.5','always x2'):
            v=(u.loc['clock']-u.loc[a]).to_numpy();i=np.random.default_rng(3).integers(16,size=(5000,16));print(f'clock minus {a}: {v.mean():.3f}',np.percentile(v[i].mean(1),[2.5,97.5]).round(3),'above 0 in',(v>0).sum(),'of 16')
