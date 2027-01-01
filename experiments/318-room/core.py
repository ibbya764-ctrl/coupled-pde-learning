"""One medium for E314 onwards, compiled with numba so that whole lives are cheap.

Fast activity (same equations as E306 and E312, on a 16 x 16 torus):
    dv = sum_d C_d (v_d - v) + 4 v(1-v)(v-.16) - w + S sum_d X_d max(v_d - v, 0)
    dw = .04 (v - w),   dr = (v - r)/6
Two kinds of memory, both sets of directed associations with strength 0..1:
    C[d,j]    place link. "When my neighbour d fires, expect me." Belongs to site j. Incoming links sum to S.
    K[h,c,m]  pattern. "After the recent moves c, expect move m." Held at one site h and not tied to where it is used.
A touched site passes on its last three moves. Any site holding a fitting pattern within REACH answers, and the answer
X raises the drive into the neighbour concerned. Nothing is copied: one holder can serve every place in reach.
Both memories learn from what was not already expected (1 - place - pattern) and lose strength when they raise a false one.
"""
import numpy as np
from numba import njit
N=16;NN=N*N;S=.1
SHIFT=[(0,1),(0,-1),(1,0),(-1,0)];OP=np.array([1,0,3,2])
_i=np.arange(NN).reshape(N,N)
NB=np.stack([np.roll(_i,s,axis=(0,1)) for s in SHIFT]).reshape(4,-1)      # NB[d,i]: neighbour d of i. Activity from it moves in direction d
POS=np.array([0,2,1,3])
TURN=np.tile(((POS[None,:]-POS[:,None])%4)[None],(NN,1,1))                # TURN[s,a,d]: at s, arrived moving a, leaving moving d. 0 on, 2 back
_y,_x=np.divmod(np.arange(NN),N)
_g=lambda a:np.minimum(np.abs(a[:,None]-a[None]),N-np.abs(a[:,None]-a[None]))
DIST=(_g(_y)+_g(_x)).astype(np.int64)
HOP=15.;GAP=110.;WAIT=100.;NC=125
# tunable numbers, in the order used by moment()
P=dict(eta=1.,rate=.35,rho=.5,reach=16.,use_c=1.,use_k=1.,blocking=1.,teach=0.,prune=0.,vivid=0.)
def params(**k):
    bad=set(k)-set(P);assert not bad,bad
    return np.array([float({**P,**k}[x]) for x in P])
def naive():return np.full((4,NN),S/4),np.zeros((NN,NC,4))
@njit(cache=True)
def reply(K,DIST,j,c,m,reach):
    """Strongest holder of a pattern within reach of j, and how strong."""
    best=0.;h=-1
    for i in range(K.shape[0]):
        if K[i,c,m]>best and DIST[i,j]<=reach:best=K[i,c,m];h=i
    return h,best
@njit(cache=True)
def moment(C,K,path,prm,learn,replay,NB,OP,TURN,DIST,dt,tail,UC,UK):
    """One journey met in the world (replay=False), or one start fired with no world at all (replay=True).
    Changes C and K in place when learn. Returns prepared, false, surprise per touch, and who set each touched site off."""
    eta,rate,rho,reach,use_c,use_k,blocking,teach,prune,vivid=prm
    n=C.shape[1];L=len(path);S=.1
    v=np.zeros(n);w=np.zeros(n);r=np.zeros(n);new=np.zeros(n);X=np.zeros((4,n));up=np.zeros(n,np.bool_)
    arr=np.full(n,-1);ctx=np.zeros(n,np.int64);conf=np.zeros(n);wait=np.full(n,np.nan);seen=np.full(n,-1e9)
    od=np.full(n,-1);oh=np.full(n,-1);oc=np.zeros(n,np.int64);om=np.zeros(n,np.int64);osh=np.zeros(n);el=np.zeros((4,n))
    sur=np.full(L,np.nan);frm=np.full(L,-1);prepared=0;false=0;fired=0
    hop=int(round(15./dt));hold=int(round(1./dt));steps=L*hop+int(round(tail/dt))
    for q in range(steps):
        t=q*dt;k=q//hop;touching=k<L and q%hop<hold
        if k<L and q%hop==0:
            j=path[k];seen[j]=t;ok=not np.isnan(wait[j])
            if k>0 and ok:prepared+=1
            wait[j]=np.nan
            d=-1;best=.05
            # A site that fired ahead keeps the cause it recorded then. By now its own follower may be the busier neighbour.
            if ok:d=od[j]
            else:
                for a in range(4):
                    el[a,j]=r[NB[a,j]]
                    if el[a,j]>best:best=el[a,j];d=a
            if learn and ok and k>0:                                  # a true expectation earns worth for whatever raised it
                UC[od[j],j]+=1-osh[j]
                if oh[j]>=0:UK[oh[j],oc[j],om[j]]+=osh[j]
            if d<0:arr[j]=-1;ctx[j]=0
            else:
                s=NB[d,j];p=max(0.,(C[d,j]/S-.25)/.75)*use_c;c=oc[j] if ok else ctx[s];m=-1;g=0.;h=-1
                if ok or arr[s]>=0:m=om[j] if ok else TURN[s,arr[s],d]
                if m>=0:
                    if use_k>0:h,g=reply(K,DIST,j,c,m,reach)
                e=max(0.,1.-p-g);sur[k]=e;frm[k]=s;f=e if blocking>0 else 1.
                if learn:
                    if use_c>0:
                        tot=0.
                        for a in range(4):C[a,j]*=np.exp(eta*el[a,j]*f);tot+=C[a,j]
                        for a in range(4):C[a,j]*=S/tot
                    if use_k>0 and m>=0:
                        if g<=.05:h=j
                        K[h,c,m]=min(1.,K[h,c,m]+rate*(e if blocking>0 else 1-g))
                arr[j]=d;ctx[j]=(c*5+m+1)%125 if m>=0 else 0
            conf[j]=vivid if replay else 1.
            for a in range(4):
                i=NB[OP[a],j];X[a,i]=0.
                if use_k>0 and arr[j]>=0 and conf[j]>0:
                    h,g=reply(K,DIST,i,ctx[j],TURN[j,arr[j],a],reach);X[a,i]=g
        for i in range(n):
            x=v[i];dv=4*x*(1-x)*(x-.16)-w[i]
            for a in range(4):
                u=v[NB[a,i]]-x;dv+=C[a,i]*u
                if X[a,i]>0 and u>0:dv+=S*X[a,i]*u
            new[i]=x+dt*dv
        if touching and new[path[k]]<1.:new[path[k]]=1.
        for i in range(n):
            if not up[i] and new[i]>.5:
                up[i]=True
                if t-seen[i]>12. and np.isnan(wait[i]):
                    d=-1;best=0.;share=0.;tot=0.;top=0.
                    for a in range(4):
                        g=r[NB[a,i]]*(C[a,i]/S+X[a,i]);el[a,i]=g;tot+=g;top=max(top,r[NB[a,i]])
                        if g>best:best=g;d=a;share=X[a,i]/(C[a,i]/S+X[a,i])
                    if d>=0:
                        for a in range(4):el[a,i]*=top/tot
                        s=NB[d,i];fired+=1;m=TURN[s,arr[s],d] if arr[s]>=0 else -1;c=ctx[s]
                        wait[i]=t;od[i]=d;osh[i]=share;oc[i]=c;om[i]=m;oh[i]=-1
                        if m>=0 and use_k>0:
                            h,g=reply(K,DIST,i,c,m,reach);oh[i]=h
                            if replay and learn:
                                # quiet time: what runs along place links teaches the patterns, and links already covered may go
                                if teach>0:
                                    if g<=.05:h=i
                                    K[h,c,m]=min(1.,K[h,c,m]+teach*(1-g))
                                if prune>0 and g>.6:
                                    for a in range(4):C[a,i]+=prune*(S/4-C[a,i])
                        arr[i]=d;ctx[i]=(c*5+m+1)%125 if m>=0 else 0;conf[i]=vivid if replay else 0.
                        for a in range(4):
                            u=NB[OP[a],i];X[a,u]=0.
                            if conf[i]>0 and use_k>0 and arr[i]>=0:
                                h,g=reply(K,DIST,u,ctx[i],TURN[i,arr[i],a],reach);X[a,u]=g*conf[i]
            elif up[i] and new[i]<.2:up[i]=False
            if not replay and t-wait[i]>100.:
                false+=1;wait[i]=np.nan
                if learn:
                    UC[od[i],i]=max(0.,UC[od[i],i]-1+osh[i])
                    if oh[i]>=0:UK[oh[i],oc[i],om[i]]=max(0.,UK[oh[i],oc[i],om[i]]-osh[i])
                    if use_c>0:
                        for a in range(4):C[a,i]+=rho*(1-osh[i])*(S/4-C[a,i])
                    if oh[i]>=0:K[oh[i],oc[i],om[i]]*=1-rho*osh[i]
            w[i]+=dt*.04*(v[i]-w[i]);r[i]+=dt*(v[i]-r[i])/6.
        for i in range(n):v[i]=new[i]
    return prepared,false,sur,frm,fired
def blank():return np.zeros((4,NN)),np.zeros((NN,NC,4))
def meet(C,K,path,prm,learn=True,turn=TURN,dt=.1,U=None):return moment(C,K,np.asarray(path,np.int64),prm,learn,False,NB,OP,turn,DIST,dt,GAP,*(blank() if U is None else U))
def dream(C,K,start,prm,turn=TURN,dt=.1):return moment(C,K,np.array([start],np.int64),prm,True,True,NB,OP,turn,DIST,dt,GAP,*blank())
def held(C):return (C.max(0)/S-.25)/.75
def size(C,K):return held(C).sum(),K.sum()
def squeeze(C,K,room,U,rule='equal',keep=.98):
    """Limited room: one budget for both memories. Over it something must give way. The rules differ in what gives way first.
    equal   everything, in proportion to its size
    worth   the less it has been right about the world lately, the faster it goes. U fades by keep per moment
    weakest the weaker it is, the faster it goes"""
    UC,UK=U;UC*=keep;UK*=keep;K[K<.02]=0;h=held(C);d=C.argmax(0);q=np.nonzero(K);k=K[q];x=np.concatenate([h,k]);tot=x.sum()
    if tot<=room:return
    u=np.concatenate([UC[d,np.arange(NN)],UK[q]])
    y=np.ones(len(x)) if rule=='equal' else 1/(1+u) if rule=='worth' else np.exp(-4*x)
    lo,hi=0.,1e6
    for _ in range(60):
        lam=(lo+hi)/2
        if (x*np.exp(-lam*y)).sum()>room:lo=lam
        else:hi=lam
    f=np.exp(-hi*y);C+=(1-f[:NN])*(S/4-C);K[q]=k*f[NN:]
def starts(C,cut=.4):
    """Sites that set others off and are not set off themselves, judged from links alone."""
    h=held(C);d=C.argmax(0);on=np.nonzero(h>cut)[0];src=NB[d[on],on]
    return np.array([s for s in np.unique(src) if h[s]<=cut],int)
def route(rng,L,start=None,ban=()):
    """Random journey that does not touch itself and keeps off banned sites."""
    for _ in range(2000):
        p=[int(rng.integers(NN)) if start is None else start]
        if p[0] in ban:
            if start is not None:return None
            continue
        while len(p)<L:
            o=[int(j) for j in NB[:,p[-1]] if int(j) not in p and int(j) not in ban and sum(int(k) in p for k in NB[:,j])==1]
            if not o:break
            p.append(int(rng.choice(o)))
        if len(p)==L:return np.array(p)
def moved(rng,p,ban=(),turn=None,flip=False,tries=600):
    """The same shape somewhere else, turned by a random quarter unless told otherwise, off the banned sites."""
    for _ in range(tries):
        y,x=p//N,p%N
        if flip:y=-y
        for _ in range(int(rng.integers(4)) if turn is None else turn):y,x=x,-y
        q=(y+rng.integers(N))%N*N+(x+rng.integers(N))%N
        if not set(q.tolist())&set(ban):return q
