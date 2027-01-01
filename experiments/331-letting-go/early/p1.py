"""Pilot 1, seeds 1633-1640, one law for the whole sheet. python p1.py touches"""
import sys;sys.path.insert(0,'..')
import numpy as np
from multiprocessing import Pool
import world
from medium import Sheet,told
from trust_old import blend,wrong
T=int(sys.argv[1]);A=dict(sheet=dict(shift=.1,floor=1e-3),quick=dict(arm='quick',born=.1,shift=.06,pull=True))
def f(seed):
    d=world.life(seed,T);S={k:Sheet(whole=True,seed=seed,**a) for k,a in A.items()};[s.live(d) for s in S.values()];_,m,P=told(d);o={}
    for name in world.TESTS:
        for i in range(4):
            q=world.test(seed,name,i,d['v'][-1],T);B=[s.copy() for s in S.values()];E={k:b.live(q) for k,b in zip(S,B)};E['told']=told(q,m,P)[0];E['half and half']=wrong((B[0].pred+B[1].pred)/2,q);E['better one, known afterwards']=np.minimum(E['sheet'],E['quick'])
            for k in(.5,.7,.8,.9):
                for s in(.3,1.):
                    o_,W,_=blend(q,B,k,s);E[f'trust keep {k} sharp {s}']=wrong(o_,q)
                    if (k,s)==(.8,1.):o.setdefault(('share',name),[]).append(W[4:15,0].mean())
            for k,e in E.items():o.setdefault((k,name),[]).append((e[4:15].mean(),e[30:].mean()))
    return {k:np.mean(v,0) for k,v in o.items()}
if __name__=='__main__':
    with Pool(4) as p:R=p.map(f,range(1633,1641))
    print(T,'touches, moments 5-15 (31-45)',list(world.TESTS))
    for k in dict.fromkeys(a for a,_ in R[0]):
        v=[np.mean([r[k,t] for r in R],0) for t in world.TESTS];print(k.ljust(34),' '.join(f'{x:.2f}' if k=='share' else f'{x[0]:.3f} ({x[1]:.3f})' for x in v))
