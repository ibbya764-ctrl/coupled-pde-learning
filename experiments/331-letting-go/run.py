"""python run.py out.csv first last [touches]"""
import sys,time,numpy as np,pandas as pd
from multiprocessing import Pool
import world
from medium import Sheet,told
from trust import blend,wrong
ARMS=dict(habit=dict(shift=.1,floor=1e-3),fresh=dict(arm='quick',born=.1,shift=.06,pull=True),bad=dict(arm='shuffled',shift=.1,floor=1e-3));WIN=((0,4),(4,8),(8,15),(15,30),(30,45));EACH=4
def cut(e):return {f'm{i+1}_{j}':e[i:j].mean() for i,j in WIN}|{'early':e[4:15].mean()}
def f(a):
    seed,T=a;d=world.life(seed,T);S={k:Sheet(seed=seed,**o) for k,o in ARMS.items()};[s.live(d) for s in S.values()];_,m,P=told(d);out=[]
    for name in world.TESTS:
        for i in range(EACH):
            q=world.test(seed,name,i,d['v'][-1],T);B={k:s.copy() for k,s in S.items()};E={k:b.live(q) for k,b in B.items()};E['told']=told(q,m,P)[0];h,g,x=B['habit'],B['fresh'],B['bad']
            p,W=blend(q,[h,g]);E['trust']=wrong(p,q);E['half and half']=wrong((h.pred+g.pred)/2,q);p,V=blend(q,[x,g]);E['trust, bad habit']=wrong(p,q);p,_=blend(q,[h,g],local=False);E['trust, one for all']=wrong(p,q)
            w={'trust':W[4:15,:,0].mean(),'trust, bad habit':V[4:15,:,0].mean()};out+=[dict(seed=seed,touches=T,arm=k,test=name,number=i,habit=w.get(k,np.nan),**cut(e)) for k,e in E.items()]
    return out
if __name__=='__main__':
    t=time.time();T=int(sys.argv[4]) if len(sys.argv)>4 else 16
    with Pool(4) as p:pd.DataFrame(sum(p.map(f,[(s,T) for s in range(int(sys.argv[2]),int(sys.argv[3])+1)],chunksize=1),[])).to_csv(sys.argv[1],index=False,float_format='%.5g')
    print('seconds',round(time.time()-t))
