"""After the held-out run, its first twelve worlds. Same mechanism, other settings, and one cheat: 'hears 128' wakes lessons after hearing all 128 touches,
though it still predicts from 32. It shows how much is lost because a patch hears too little."""
import pandas as pd,numpy as np
from multiprocessing import Pool
V={'as run':{},'hears 128 (cheat)':{},'no carry-over':dict(carry=0.),'wider patch (24)':dict(patch=24),'narrow patch (4)':dict(patch=4),'milder styles (2.5)':{}}
SRC=open('awake.py').read();a_='g32=wake(T.fit(X[32],32,new)';assert SRC.count(a_)==1;NS={}
def ns(v):
    if v not in NS:g={'__name__':'x'};exec(SRC.replace(a_,'g32=wake(T.fit(X[128],128,new)') if 'hears' in v else SRC,g);NS[v]=g
    return NS[v]
def f(a):
    s,h,arm,v=a;import method;g=ns(v);method.STRETCH.update(dict(A=2.5,C=2.5,B=.4) if 'milder' in v else dict(A=4.,C=4.,B=.25));return [{**o,'setting':v} for o in g['live'](s,h,arm,**V[v])]
def ci(v):v=np.asarray(v,float);i=np.random.default_rng(328).integers(len(v),size=(5000,len(v)));return f'{v.mean():6.3f} [{np.percentile(v[i].mean(1),2.5):.3f}, {np.percentile(v[i].mean(1),97.5):.3f}]'
if __name__=='__main__':
    J=[(s,h,a,v) for s in range(3401,3413) for h in('ABC','ABX') for v in V for a in(('law','told','medium') if v in('as run','milder styles (2.5)') else ('medium',))]
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,J,chunksize=1),[]))
    d=d[d.season==3]
    for h,hi,t in(('ABX',40,'X, half and half'),('ABC',10,'C, first ten problems')):
        c=d[(d.history==h)&(d.k<=hi)].groupby(['setting','arm','seed'])[['e','right']].mean();print(t+': one law minus this | share of places awake to their own kind')
        for v in V:
            for a in('told','medium'):
                if (v,a) in c.index.droplevel(2):print('  ',v.ljust(20),a.ljust(7),ci(c.e['milder styles (2.5)' if 'milder' in v else 'as run','law']-c.e[v,a]),'|',round(c.right[v,a].mean(),2))
