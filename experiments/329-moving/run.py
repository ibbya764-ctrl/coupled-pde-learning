"""python run.py out.csv first last [touches] [workers]"""
import sys,time,pandas as pd,numpy as np
from multiprocessing import Pool
import world
from medium import Sheet,told
ARMS=dict(sheet=dict(shift=.1,floor=1e-3),                              # every place has its own law, quick and slow part
          quick=dict(arm='quick',born=.1,shift=.06,pull=True),         # no past: the same life, but no slow part. Its law may shift in every way alike
          shuffled=dict(arm='shuffled',shift=.1,floor=1e-3),            # the slow part's ways, just as strong, turned at random
          reset=dict(arm='reset',born=.05,shift=.01,pull=True),         # no past, but told of every switch, and starting its law afresh there
          whole=dict(whole=True,shift=.1,floor=1e-3))                   # an ordinary estimate: one law for all places, from all touches at once, with the same two parts
WIN=((0,4),(4,8),(8,15),(15,30),(30,45));EACH=4
def cut(e):return {f'm{i+1}_{j}':e[i:j].mean() for i,j in WIN}|{'early':e[4:15].mean()}
def f(a):
    seed,arm,T=a;d=world.life(seed,T);out=[]
    if arm=='told':e,m,P=told(d)
    else:s=Sheet(seed=seed,**ARMS[arm]);e=s.live(d)
    k=np.cumsum(d['since']==0);out=[dict(seed=seed,touches=T,arm=arm,test=f'life{i}',number=0,loud=np.nan,**{c:np.mean([x[c] for x in(cut(e[k==j]) for j in range(i+1,i+16) if (k==j).sum()>=45)]) for c in cut(e[:45])}) for i in(0,15,30)]
    for name in world.TESTS:
        for i in range(EACH):
            q=world.test(seed,name,i,d['v'][-1],T)
            if arm=='told':e=told(q,m,P)[0];loud=np.nan
            else:b=s.copy();e=b.live(q);loud=np.sqrt((b.m**2).sum(1)).max()
            out.append(dict(seed=seed,touches=T,arm=arm,test=name,number=i,loud=loud,**cut(e)))
    return out
if __name__=='__main__':
    t=time.time();T=int(sys.argv[4]) if len(sys.argv)>4 else 16
    with Pool(int(sys.argv[5]) if len(sys.argv)>5 else 4) as p:d=pd.DataFrame(sum(p.map(f,[(s,a,T) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for a in('told',*ARMS)],chunksize=1),[]))
    d.to_csv(sys.argv[1],index=False,float_format='%.5g');print('seconds',round(time.time()-t))
