import numpy as np,pandas as pd,time
from multiprocessing import Pool
from clocks import *
ARMS=['separate','separate_fast','no_deep','persist','average','compare','compare_earned','told']
CH=[('nothing',0),('thing',0),('world',0),('drift',.25),('drift',.5),('drift',.75),('drift',1.)]
def f(a):
    seed,(ch,sh),g=a;s=script(seed,ch,sh,gains=g);o=[]
    for arm in ARMS:
        x=live(s,arm);d=s['shift']*(s['hit'] if ch=='drift' else 0*s['hit']);res=(x['clock_moved']+d)/SIZE;fi=pd.DataFrame(x['first'],columns=['p','i','n','e'])
        if ch=='drift':fi=fi[s['hit'][fi.p]]
        q=x['err'][BIRTH:];o.append(dict(seed=seed,change=ch,share=sh,gains=g,arm=arm,early=np.nanmean(q[:200]),late=np.nanmean(q[400:]),hit=np.abs(res[s['hit']]).mean() if ch=='drift' else np.nan,healthy=np.abs(res[~s['hit']]).mean() if sh<1 else np.nan,first0=fi[fi.n==0].e.mean(),first4=fi[fi.n>=4].e.mean()))
    return o
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,c,g) for s in range(1601,1609) for c in CH for g in('known','unknown')]),[]))
    d.to_csv('pilot1.csv',index=False);pd.set_option('display.width',200)
    print('seconds',round(time.time()-t))
    for g in('known','unknown'):
        for c in('hit','healthy','early','late','first4'):print('\n',g,c);print(d[d.gains==g].groupby(['change','share','arm'],sort=False)[c].mean().unstack().round(2).to_string())
