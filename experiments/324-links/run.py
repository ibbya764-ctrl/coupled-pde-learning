"""python run.py out first last [workers]. Writes out_learn.csv and out_quiet.csv"""
import sys,time,pandas as pd
from multiprocessing import Pool
from links import *
QUIET=('kept','none','still','stir','waves','waves_own','by_itself','louder');STEPS=(0,50,200,600)
def f(a):
    s,life,n=a;o,pq,w=live(s,life,n);q=[];R,sg,_=w;same=R[A]==R[B];tr=np.where(same,sg[A]*sg[B],0);size={}
    for kind in QUIET:
        now=pq;gone=0
        for steps in STEPS:
            if kind=='louder':r=likeness(pq);r=np.clip(r*size[steps]/np.abs(r).mean(),-.97,.97)   # the lesson as learned, turned up to the strength that waves_own reached
            else:now=quiet(now,kind,steps-gone,s*1000+steps);gone=steps;r=likeness(now)
            if kind=='waves_own':size[steps]=np.abs(r).mean()
            e=score(system('links',r,w,None),(R,sg,np.random.default_rng([s,5])),12).mean(0)
            q.append(dict(seed=s,life=life,lesson=n,kind=kind,steps=steps,**{f'e{j}':v for j,v in zip(AT,e)},inside=(r*tr)[same].mean(),wall=np.abs(r[~same]).mean(),lost=((r*tr)[same]<.4).mean(),leak=(np.abs(r[~same])>.4).mean()))
    return (o if n==60 else []),q
if __name__=='__main__':
    t=time.time()
    with Pool(int(sys.argv[4]) if len(sys.argv)>4 else 4) as p:x=p.map(f,[(s,l,n) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for l in('walls','flipped') for n in(60,20,8)],chunksize=1)
    pd.DataFrame(sum([a for a,_ in x],[])).to_csv(sys.argv[1]+'_learn.csv',index=False);pd.DataFrame(sum([b for _,b in x],[])).to_csv(sys.argv[1]+'_quiet.csv',index=False);print('seconds',round(time.time()-t))
