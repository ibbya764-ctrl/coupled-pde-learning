"""After the held-out run, its first twelve worlds. Same mechanism, other settings."""
import method,pandas as pd,numpy as np
from multiprocessing import Pool
from recall import *
from report_ci import ci
V={'as run':{},'no carry-over between problems':dict(carry=0.),'room for 3 lessons':dict(most=3),'milder styles (2.5)':{}}
def f(a):
    s,h,arm,v=a;method.STRETCH.update(dict(A=2.5,C=2.5,B=.4) if v=='milder styles (2.5)' else dict(A=4.,C=4.,B=.25));q=dict(V[v])
    if arm=='far':q['new']=3.2
    return [{**o,'setting':v} for o in live(s,h,arm,**q)]
if __name__=='__main__':
    J=[(s,h,a,v) for s in range(3301,3313) for h in('ABCA','OBCA') for v in V for a in(('law','ring','settle','far') if v in('as run','milder styles (2.5)') else ('ring','settle'))]
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,J,chunksize=1),[]))
    d=d[d.season==3]
    for lo,hi,t in((1,10,'first ten problems of C'),(1,1,'first problem of C')):
        c=d[d.k.between(lo,hi)].groupby(['setting','arm','history','seed']).e.mean();print(t+': gain from having met A | one law minus this, after A, B')
        for v in V:
            for a in('law','ring','settle','far'):
                if (v,a) in c.index.droplevel([2,3]):x=c[v,a];w=c['milder styles (2.5)' if 'milder' in v else 'as run','law']['ABCA'];print('  ',v.ljust(31),a.ljust(7),ci(x['OBCA']-x['ABCA']),'|',ci(w-x['ABCA']))
