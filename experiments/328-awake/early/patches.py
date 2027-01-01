"""Pilot only. How well can one patch tell A from B by ear, at different patch sizes?"""
import sys;sys.path.insert(0,'.')
from awake import *
from multiprocessing import Pool
def f(a):
    seed,patch,c=a;X={}
    for sty in 'AB':X[sty]=np.stack([(lambda q:hear(q[1][:c],q[2][:c],patch))(problem((layout(seed,sty,k//10),np.ones(M),np.random.default_rng([seed,k+40*(sty=='B'),7])))) for k in range(40)])
    r=np.concatenate([X[s]-X[s][:30].mean((0,1)) for s in 'AB']);S=np.einsum('kmi,kmj->ij',r,r)/r.shape[0]/M;W=np.linalg.inv(S+1e-3*np.eye(11));d=lambda x,s:np.einsum('...i,ij,...j->...',x-X[s][:30].mean((0,1)),W,x-X[s][:30].mean((0,1)))
    l=np.stack([(d(X['A'][30:],'B')-d(X['A'][30:],'A'))/2,(d(X['B'][30:],'A')-d(X['B'][30:],'B'))/2]);own=d(X['A'][30:],'A');ot=d(X['A'][30:],'B')
    return [patch,c,(l>0).mean(),l.mean(),(l.mean(2)>0).mean(),l.mean(2).mean()/l.mean(2).std(),own.mean(),ot.mean(),np.sqrt(np.diag(S)).mean()]
if __name__=='__main__':
    with Pool(4) as p:r=np.array(p.map(f,[(s,q,c) for s in range(1601,1609) for q in(2,6,12,24,60) for c in(32,128)]))
    print('patch touches | one place right | its evidence | sheet average right | its mean/sd | distance to own, other | waver')
    for q in(2,6,12,24,60):
        for c in(32,128):print(np.round(r[(r[:,0]==q)&(r[:,1]==c)].mean(0),2))
