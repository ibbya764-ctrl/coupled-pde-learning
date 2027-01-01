"""python run.py out.csv first last [workers]"""
import sys,time,pandas as pd
from multiprocessing import Pool
from paths import *
def f(a):s,l,arm=a;return live(s,arm,l,**ARMS[arm])
if __name__=='__main__':
    t=time.time()
    with Pool(int(sys.argv[4]) if len(sys.argv)>4 else 4) as p:d=pd.DataFrame(sum(p.map(f,[(s,l,a) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for l in LIFE for a in ARMS]),[]))
    d.to_csv(sys.argv[1],index=False);print('seconds',round(time.time()-t))
