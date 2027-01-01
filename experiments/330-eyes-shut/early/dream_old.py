"""E330. Running laws with nothing coming in. A dream is the same running ahead that the sheet does all its life, with the eyes shut.

look      a new pattern, seen once, settles through even links
run       one law after another. Each place also keeps the trace it always keeps: how its expectation would differ had its law been a little different. With how unsure
          it is of its law, that says how unsure it is of its picture. fade=True lets a place's expectation fade as that doubt grows
"""
import numpy as np
from links import M,NOISE
from medium import EVEN,LOUD,D,_ahead
from method import SIDE,WIDE
import world
_LOOK=EVEN@np.linalg.inv(EVEN+NOISE**2*np.eye(M))
def look(seen):return _LOOK@seen
def run(m,laws,doubts=None,fade=False):
    """laws: list of laws (places x 20), one per moment. doubts: for each, how unsure (places x 20 x 20). Returns the picture after every moment, and its doubt"""
    m=m.copy();tr=np.zeros((M,2,D));F=np.empty((M,10));out=[];dd=[];was=np.zeros(M)
    for t,w in enumerate(laws):
        _ahead(m,w,F,tr,SIDE,LOUD);d=np.zeros(M)
        if doubts is not None:
            V=doubts[t];d=np.einsum('poi,pij,poj->p',tr,V,tr) if len(V)>1 else np.einsum('poi,ij,poj->p',tr,V[0],tr)
        if fade:size=WIDE@(m**2).sum(1)+1e-3;s=np.exp(-np.maximum(d-was,0)/2/size);m*=s[:,None];tr*=s[:,None,None];d=d*s*s;was=d
        out.append(m.copy());dd.append(d)
    return np.array(out),np.array(dd)
def true(v,laws):
    out=[]
    for c in laws:v=world.FRESH*world.move(v,c);out.append(v)
    return np.array(out)
def wrong(p,v):"""1 is an empty picture""";return np.sqrt(((p-v)**2).sum((1,2))/(v**2).sum((1,2)))
def course(laws,n):
    """n laws taken evenly from the course its law took"""
    return [laws[int(round((k+1)*len(laws)/n))-1] for k in range(n)]
def live(s,d,blink=10,every=5,doubt=lambda s:s.V.copy()):
    """Lives through d. Every few moments, without closing its eyes, the sheet also runs its last ten laws from the picture it has, as if its eyes were shut, and waits. When those
    moments have come it sees, at the places then touched, how wrong it was, and learns what its doubt is worth. Returns k: real error for each part of doubt"""
    n=len(d['at']);L=[];wait=[];D_=[];E_=[];err=[]
    for t in range(n):
        err.append(s.live({k:v[t:t+1] for k,v in d.items()})[0]);L.append((s.w.copy(),doubt(s)));L=L[-blink:]
        for (due,p,q) in [x for x in wait if x[0]==t]:at=d['at'][t];D_.append(q[at].mean());E_.append(((d['z'][t]-p[at])**2).sum(1).mean()-2*NOISE**2)
        wait=[x for x in wait if x[0]>t]
        if t%every==0 and t>=100:p,q=run(s.m,[a for a,_ in L],[b for _,b in L]);wait.append((t+blink,p[-1],q[-1]))
    D_,E_=np.array(D_),np.array(E_);return np.array(err),D_,E_
