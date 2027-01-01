"""python run.py out.csv first last [dt]. Three parts, one medium. See README.md."""
import sys,time,pandas as pd,numpy as np
from multiprocessing import Pool
from kin import *
RATE=.1;ETA=1.5
def practise(seed,P,order,rel,strange,room,dt,log,quiet='none',groups=None,**kw):
    aw=params(eta=ETA,**{'rate':RATE,**kw});sl=params(eta=ETA,**{'rate':RATE,**kw},teach=kw.get('rate',RATE),vivid=float(quiet=='vivid'));C,K=naive();g=np.random.default_rng([seed,34]);o=[]
    for m,i in enumerate(order):
        meet(C,K,P[i],aw,dt=dt);squeeze(C,K,room)
        if quiet!='none':
            s=starts(C)
            if len(s):dream(C,K,int(g.choice(s)),sl,dt=dt);squeeze(C,K,room)
        if m+1 in log:
            a,b=size(C,K);z=[score(C,K,p,aw,dt=dt)[0] for p in P];r=score(C,K,rel,aw,dt=dt);t=score(C,K,strange,aw,dt=dt)
            e=dict(n=m+1,known=np.mean(z),relative=r[0],stranger=t[0],stranger_false=t[2],place=a,pattern=b)
            if groups:e.update(kin=np.mean([z[i] for i in groups[0]]),loners=np.mean([z[i] for i in groups[1]]))
            o.append(e)
    return o
def turns(seed,J,n):
    g=np.random.default_rng([seed,35]);o=[]
    while len(o)<n:o+=[int(x) for x in g.permutation(J)]
    return o[:n]
def f(a):
    part,s,arm,dt=a
    if part=='variety':
        J,kind=arm;P,rel,st=world(s,True,6);n=48 if kind=='awake_twice' else 24
        kw=dict(blocking=0.) if kind=='no_blocking' else dict(use_k=0.) if kind=='place_only' else {}
        r=practise(s,P[:J],turns(s,J,n),rel,st,np.inf,dt,(n,),kind if kind in('replay','vivid') else 'none',**kw);tag=dict(J=J,kind=kind)
    elif part=='rate':
        J,kind,rate=arm;P,rel,st=world(s,True,6);r=practise(s,P[:J],turns(s,J,24),rel,st,np.inf,dt,(24,),'vivid' if kind=='vivid' else 'none',rate=rate);tag=dict(J=J,kind=kind,rate=rate)
    elif part=='unrelated':
        kind,room=arm;P,rel,st=world(s,False,6);r=practise(s,P,turns(s,6,48),rel,st,room,dt,(48,),kind if kind in('replay','vivid') else 'none',use_k=float(kind!='place_only'));tag=dict(kind=kind,room=room)
    elif part=='room':
        fam,room,mem,reach=arm;P,rel,st=world(s,fam=='kin',6);r=practise(s,P,turns(s,6,48),rel,st,room,dt,(48,),use_k=float(mem=='both'),reach=reach);tag=dict(family=fam,room=room,kind=mem,reach=reach)
    else:
        room,mem=arm;P,rel,st=world(s,True,3);Q=mixed(s,P,rel,st);r=practise(s,P+Q,turns(s,6,48),rel,st,room,dt,(48,),groups=((0,1,2),(3,4,5)),use_k=float(mem=='both'));tag=dict(room=room,kind=mem)
    return [dict(part=part,seed=s,**tag,**x) for x in r]
def mixed(s,P,rel,st):
    """Three unrelated journeys to live beside three relatives."""
    rng=np.random.default_rng([s,36]);ban=set(np.concatenate([*P,rel,st]).tolist());Q=[]
    while len(Q)<3:
        q=moved(rng,route(rng,L),ban)
        if q is not None:Q.append(q);ban|=set(q.tolist())
    return Q
def jobs(S,dt):
    V=[(J,k) for J in(1,2,3,6) for k in('awake','replay','vivid','no_blocking','place_only')]+[(1,'awake_twice')]
    R=[(fam,room,mem,16.) for fam in('kin','strangers') for room in(8.,12.,16.,24.,32.,np.inf) for mem in('place','both')]+[('kin',room,'both',5.) for room in(8.,12.,16.,24.,32.,np.inf)]
    M=[(room,mem) for room in(8.,12.,16.,24.,32.,np.inf) for mem in('place','both')]
    return [(p,s,a,dt) for s in S for p,A in(('variety',V),('room',R),('mixed',M),('rate',[(J,k,x) for J in(1,6) for k in('awake','vivid') for x in(.05,.2,.35)]),('unrelated',[(k,m) for k in('place_only','awake','replay','vivid') for m in(16.,np.inf)])) for a in A]
if __name__=='__main__':
    t=time.time();dt=float(sys.argv[4]) if len(sys.argv)>4 else .1
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,jobs(range(int(sys.argv[2]),int(sys.argv[3])+1),dt),chunksize=6),[]))
    d.to_csv(sys.argv[1],index=False);print('seconds',round(time.time()-t))
