"""python run.py out.csv first last [workers]"""
import sys,time,pandas as pd
from multiprocessing import Pool
from life import *
K=(('none',0),('stir',.25),('stir',1),('waves_own',.05),('waves_own',.125),('waves_own',.25),('waves_own',.5),('waves_own',1),('by_itself',.25),('by_itself',1))
def f(a):
    s,fa=a;o=[]
    for k,m in K:
        x=live(s,k,m,fa);o+=[{**i,'arm':f'{k} {m*4:g}' if m else k} for i in x]
        if (k,m)==('waves_own',.25):o+=[{**i,'arm':'louder'} for i in live(s,'none',0,fa,size=[i['size'] for i in x])]
    for m in(.25,.5,1):o+=[{**i,'arm':f'listens {m*4:g}'} for i in live(s,'waves_own',m,fa,listens=True)]
    return [{**i,'fade':fa} for i in o]
if __name__=='__main__':
    t=time.time()
    with Pool(int(sys.argv[4]) if len(sys.argv)>4 else 4) as p:d=pd.DataFrame(sum(p.map(f,[(s,fa) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for fa in(.005,.02)],chunksize=1),[]))
    d.to_csv(sys.argv[1],index=False,float_format='%.5g');print('seconds',round(time.time()-t))
