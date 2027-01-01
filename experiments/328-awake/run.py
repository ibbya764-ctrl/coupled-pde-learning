"""python run.py out.csv first last [workers]"""
import sys,time,pandas as pd
from multiprocessing import Pool
from awake import *
ARMS=('law','told','store','whole','alone','medium')
def f(a):return live(*a)
if __name__=='__main__':
    t=time.time()
    with Pool(int(sys.argv[4]) if len(sys.argv)>4 else 4) as p:d=pd.DataFrame(sum(p.map(f,[(s,h,a) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for h in('ABC','OBC','ABX') for a in ARMS],chunksize=1),[]))
    d.to_csv(sys.argv[1],index=False,float_format='%.5g');print('seconds',round(time.time()-t))
