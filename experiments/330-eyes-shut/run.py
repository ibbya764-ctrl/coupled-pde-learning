"""python run.py out.csv first last [touches] [workers]"""
import sys,time,numpy as np,pandas as pd
from multiprocessing import Pool
import world
from medium import Sheet
from dream import look,run,course,twice,true,wrong
ARMS=dict(sheet=dict(shift=.1,floor=1e-3),quick=dict(arm='quick',born=.05,shift=.06,pull=True),shuffled=dict(arm='shuffled',shift=.1,floor=1e-3),whole=dict(whole=True,shift=.1,floor=1e-3))   # as in E329
EACH=3;PLAN=((4,5),(8,5),(20,5),(8,15))                                  # moments each change is shown, moments each is then imagined
def piece(d,i,j):return {k:v[i:j] for k,v in d.items()}
def pictures(m,laws,go):
    """every way of using what it was shown. The sheet's own is 'twice'. All others get something from us, or leave something out"""
    h=len(laws)//2;A,B=laws[:h],laws[h:];n=2*go;a,b=A[-1],B[-1];mid=np.mean(laws,0);o={}
    o['twice'],dis=twice(m,laws,n);o['once']=run(m,course(laws,n));o['copies']=run(m,[a]*go+[b]*go);o['wrong order']=twice(m,B+A,n)[0];o['average']=run(m,[mid]*n);o['first only']=twice(m,A,go)[0];o['second only']=twice(m,B,go)[0];return o,dis
def f(a):
    seed,arm,T=a;d=world.life(seed,T);s=Sheet(seed=seed,**ARMS[arm]);s.live(d);out=[]
    for pair in world.PAIRS:
        for i in range(EACH):
            for shown,go in PLAN:
                q,(A,B),seen,v=world.trial(seed,pair,i,d['v'][-1],shown,go,T);b=s.copy();laws=[]
                for t in range(2*shown):b.live(piece(q,t,t+1));laws.append(b.w.copy())
                m=look(seen);P,dis=pictures(m,laws,go);P['told']=true(m,[A]*go+[B]*go);P['told, wrong order']=true(m,[B]*go+[A]*go);P['told, average']=true(m,[(A+B)/2]*2*go)
                out+=[dict(seed=seed,touches=T,arm=arm,pair=pair,number=i,shown=shown,go=go,run=k,wrong=wrong(p,v[-1]),loud=np.sqrt((p**2).sum(1)).max(),disagree=dis) for k,p in P.items()]
    return out
if __name__=='__main__':
    t=time.time();T=int(sys.argv[4]) if len(sys.argv)>4 else 16
    with Pool(int(sys.argv[5]) if len(sys.argv)>5 else 4) as p:d=pd.DataFrame(sum(p.map(f,[(s,a,T) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for a in ARMS],chunksize=1),[]))
    d.to_csv(sys.argv[1],index=False,float_format='%.5g');print('seconds',round(time.time()-t))
