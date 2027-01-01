"""python run.py out.csv first last"""
import sys,time,pandas as pd
from multiprocessing import Pool
from relations import *
ARMS=('scratch',*LEVELS,'all','earned','told')
def f(a):
    s,k=a;W=world(s,k);return [dict(seed=s,kind=k,arm=arm,**o) for arm in ARMS if not(arm=='told' and k in('nothing','bent')) for o in live(W,arm)]
if __name__=='__main__':
    t=time.time()
    with Pool(int(sys.argv[4]) if len(sys.argv)>4 else 4) as p:d=pd.DataFrame(sum(p.map(f,[(s,k) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for k in KINDS]),[]))
    d.to_csv(sys.argv[1],index=False);print('seconds',round(time.time()-t))
