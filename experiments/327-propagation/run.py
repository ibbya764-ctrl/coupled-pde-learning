"""python run.py out.csv first last [workers]"""
import sys,time,pandas as pd
from multiprocessing import Pool
from recall import *
ARMS={'law':{},'told':{},'ring':{},'ring_unweighed':dict(learned=False),'settle':{},'settle_look':{},'near':dict(new=2.5),'far':dict(new=3.2)}
def f(a):s,h,n=a;return [{**o,'arm':n} for o in live(s,h,n.replace('_unweighed',''),**ARMS[n])]
if __name__=='__main__':
    t=time.time()
    with Pool(int(sys.argv[4]) if len(sys.argv)>4 else 4) as p:d=pd.DataFrame(sum(p.map(f,[(s,h,a) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for h in('ABCA','OBCA') for a in ARMS],chunksize=1),[]))
    d.to_csv(sys.argv[1],index=False,float_format='%.5g');print('seconds',round(time.time()-t))
