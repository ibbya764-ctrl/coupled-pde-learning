"""python run.py out.csv first last. Every change, every medium, every world."""
import sys,time,numpy as np,pandas as pd
from multiprocessing import Pool
from clocks import *
ARMS=['separate','separate_fast','no_deep','persist','average','average_earned','compare','compare_earned','told']
CH=[('nothing',0),('thing',0),('world',0),('drift',.25),('drift',.5),('drift',.75),('drift',1.),('relay',1.)]
def f(a):
    seed,(ch,sh),g=a;s=script(seed,ch,sh,gains=g);o=[]
    for arm,tell,kw in [(a,'raw',{}) for a in ARMS]+[('compare','relation',{}),('compare','none',{}),('compare_used_to_it','raw',dict(et=.01)),('compare_bends','raw',dict(firm=.25))]:
        with np.errstate(all='ignore'):
            x=live(s,arm.replace('_used_to_it','').replace('_bends',''),tell=tell,**kw);res=np.abs(x['clock_moved']+s['drift'][-1])/SIZE;res=np.minimum(res,9);fi=pd.DataFrame(x['first'],columns=['p','i','n','e']);q=x['err'][BIRTH:];le=teach(s,x)
        if ch=='drift':fi=fi[s['hit'][fi.p]]
        o.append(dict(seed=seed,change=ch,share=sh,gains=g,arm=arm,tell=tell,clock_wrong=res.mean(),hit=res[s['hit']].mean() if s['hit'].any() else np.nan,healthy=res[~s['hit']].mean() if sh<1 else np.nan,
            early=min(9,np.nanmean(q[:200])),late=min(9,np.nanmean(q[1600:])),first=fi[(fi.n>=4)&(fi.i!=I-1)].e.mean(),**{'lesson_'+k:min(9,v) for k,v in le.items()}))
    return o
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,c,g) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for c in CH for g in('known','unknown')],chunksize=3),[]))
    d.to_csv(sys.argv[1],index=False);print('seconds',round(time.time()-t))
