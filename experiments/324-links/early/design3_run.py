"""python run.py out first last [workers]. Writes out_learn.csv and out_quiet.csv"""
import sys,time,pandas as pd
from multiprocessing import Pool
from links import *
QUIET=('kept','none','still','stir','waves')
def f(a):
    s,life,n=a;o,pq,w=live(s,life,n);q=[];R,sg,_=w;same=R[A]==R[B];tr=np.where(same,sg[A]*sg[B],0)
    for kind in QUIET:
        now=pq;gone=0
        for steps in(0,30,100,300):
            now=quiet(now,kind,steps-gone,s*1000+steps);gone=steps;r=likeness(now);S=system('links',r,w,None);e=score(S,(R,sg,np.random.default_rng([s,5])),12).mean(0)
            q.append(dict(seed=s,life=life,lesson=n,kind=kind,steps=steps,**{f'e{j}':v for j,v in zip(AT,e)},inside=(r*tr)[same].mean(),wall=np.abs(r[~same]).mean(),lost=((r*tr)[same]<.5).mean(),leak=(np.abs(r[~same])>.5).mean()))
    return (o if n==60 else []),q
if __name__=='__main__':
    t=time.time()
    with Pool(int(sys.argv[4]) if len(sys.argv)>4 else 4) as p:x=p.map(f,[(s,l,n) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for l in('walls','flipped') for n in(60,8)],chunksize=1)
    pd.DataFrame(sum([a for a,_ in x],[])).to_csv(sys.argv[1]+'_learn.csv',index=False);pd.DataFrame(sum([b for _,b in x],[])).to_csv(sys.argv[1]+'_quiet.csv',index=False);print('seconds',round(time.time()-t))
