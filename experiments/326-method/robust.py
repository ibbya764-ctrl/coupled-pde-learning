"""After the held-out run, sixteen held-out worlds. No new mechanism.
1. Is a stored lesson poor, or hard to find? album_told hands the sheet the copy that was put away at problem 30, whenever A's style is met.
2. Other settings."""
import method,pandas as pd,numpy as np
from multiprocessing import Pool
from method import *
V={'as run':{},'all places touched':dict(touches=256),'milder style (2.5)':{},'one layout a season':dict(kinds=1),'copies every 10':dict(every=10)}
def told(seed,h):
    """album_told, by making kept_A take its law from the recent law at problem 30."""
    src=open('method.py').read().replace("if k==n:A1=store[0].copy(1.)","if k==30:A1=recent.copy(1.)").replace("elif arm=='kept_A':like=(A1 if A1 is not None and name in 'AC' else store[0]).says(f)","elif arm=='kept_A':like=(A1 if k>=40 and name in 'AC' else store[0]).says(f)")
    assert 'k==30' in src and 'k>=40' in src;g={};exec(src,g);return [{**o,'arm':'album_told'} for o in g['live'](seed,h,'kept_A')]
def f(a):
    s,h,arm,v=a
    if arm=='album_told':return [{**o,'setting':v} for o in told(s,h)]
    for k in 'ABC':method.STRETCH[k]={'A':4.,'C':4.,'B':.25}[k] if v!='milder style (2.5)' else {'A':2.5,'C':2.5,'B':.4}[k]
    return [{**o,'setting':v} for o in live(s,h,arm,**V[v])]
def ci(v):i=np.random.default_rng(326).integers(len(v),size=(5000,len(v)));return f'{v.mean():6.3f} [{np.percentile(v[i].mean(1),2.5):.3f}, {np.percentile(v[i].mean(1),97.5):.3f}]'
if __name__=='__main__':
    J=[(s,h,a,v) for s in range(3201,3217) for h in('ABCA','OBCA') for v in V for a in(('law','recalled','kept_A','album_told','album') if v=='as run' else ('law','recalled','kept_A'))]
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,J,chunksize=2),[]))
    c=d[(d.season==3)&(d.k<=10)].groupby(['setting','arm','history','seed']).e.mean()
    print('First ten problems of C. Gain from having met A (never met A minus met A), and error after meeting A');
    for v in V:
        for a in ('law','album','recalled','album_told','kept_A'):
            if (v,a) in c.index.droplevel([2,3]):x=c[v,a];print('  ',v.ljust(20),a.ljust(11),ci((x['OBCA']-x['ABCA']).to_numpy()),' error',round(x['ABCA'].mean(),3))
    x=c['as run'];print('after A, B: recalled minus album_told',ci((x['recalled']['ABCA']-x['album_told']['ABCA']).to_numpy()));print('after A, B: album_told minus kept_A   ',ci((x['album_told']['ABCA']-x['kept_A']['ABCA']).to_numpy()))
