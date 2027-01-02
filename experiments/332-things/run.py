"""python run.py out.csv first last [touches]"""
import sys,time,numpy as np,pandas as pd
from multiprocessing import Pool
import world
from links import M
from medium import Sheet,Layers,told
from trust import blend,wrong
H=dict(shift=.1,floor=1e-3);Q=dict(arm='quick',born=.1,shift=.06,pull=True)
VIEWS={'wide':H,'narrow':dict(H,steps=4),'fresh wide':Q,'fresh narrow':dict(Q,steps=4),'one law':dict(H,whole=True)}
TRUST={'sheet':('wide','narrow'),'sheet, no past':('fresh wide','fresh narrow'),'sheet and a fresh look':('wide','narrow','fresh narrow')};EACH=4
def cut(e):return dict(early=e[4:15].mean(),late=e[15:].mean())
def halves(w,metric,r,tries=8):
    """split the places into two by their laws alone (in the ways laws have had to differ)"""
    X=w@np.linalg.cholesky(metric);best=None
    for _ in range(tries):
        c=X[r.permutation(M)[:2]]
        for _ in range(20):
            g=((X[:,None]-c[None])**2).sum(2).argmin(1)
            if g.min()==g.max():break
            c=np.array([X[g==k].mean(0) for k in(0,1)])
        s=((X-c[g])**2).sum()
        if best is None or s<best[0]:best=(s,g)
    return best[1]
def agree(g,k):a=(g==k).mean();return max(a,1-a)
def f(a):
    seed,T=a;d=world.life(seed,T);S={k:Sheet(seed=seed,**o) for k,o in VIEWS.items()};S['two laws']=Layers(seed,**H);[s.live(d) for s in S.values()];_,m,P=told(d);out=[];r=np.random.default_rng([seed,9])
    for name in('apart','alike','new'):
        for i in range(EACH):
            q=world.test(seed,name,i,d['end'],T);B={k:s.copy() for k,s in S.items()};E={k:b.live(q) for k,b in B.items()};E['told']=told(q,m,P)[0];x={}
            for k,w in TRUST.items():
                p,W=blend(q,[B[j] for j in w]);E[k]=wrong(p,q)
                if k=='sheet':
                    b=q['thing'][-1];edge=np.zeros(M,bool)
                    from method import SIDE
                    for s in SIDE:edge|=b[s]!=b
                    L=sum(W[-1][:,j:j+1]*B[v].w for j,v in enumerate(w));g=halves(L,np.linalg.inv(B['narrow'].ways.mean(0)+1e-3*np.eye(20)),r);o=world.test(seed+5000,name,i,d['end'],T)['thing'][-1];o=np.roll(o.reshape(16,16),r.integers(0,16,2),(0,1)).ravel()
                    x=dict(narrow_edge=W[15:,edge,1].mean(),narrow_inside=W[15:,~edge,1].mean(),as_one=agree(g,b),as_one_chance=agree(g,o),thing=b.mean())
            out+=[dict(seed=seed,touches=T,arm=k,test=name,number=i,**(x if k=='sheet' else {}),**cut(e)) for k,e in E.items()]
    return out
if __name__=='__main__':
    t=time.time();T=int(sys.argv[4]) if len(sys.argv)>4 else 32
    with Pool(4) as p:pd.DataFrame(sum(p.map(f,[(s,T) for s in range(int(sys.argv[2]),int(sys.argv[3])+1)],chunksize=1),[])).to_csv(sys.argv[1],index=False,float_format='%.5g')
    print('seconds',round(time.time()-t))
