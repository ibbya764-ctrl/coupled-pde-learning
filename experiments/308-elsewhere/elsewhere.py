"""python elsewhere.py out.csv first last [dt]. Practise a journey in one place, then meet it somewhere else.

Besides its links, each site holds a movement memory K[recent moves, next move], a value in 0..1 per entry.
A firing site passes its last three moves on to the neighbour it sets off. Entries learn from touches, fail
with false expectations, and obey a local bistable law that lets strong ones spread and lets faint ones fade.
Confidence travels with the activity and scales the drive from K. Each step without a touch multiplies it by FADE,
and a touch resets it to 1. With FADE 0 only a touched site can launch an expectation from its movement memory.
"""
import sys,csv,time
from multiprocessing import Pool
from medium import *
L=16;HOP=15.;GAP=160.;WAIT=170.;ETA=1.;RHO=.5;PRACTICE=5;TEST=4;RESTS=(0,6000)
RATE=.35;R=.02;A0=.15;D=.05;SLOW=10.
POS=np.array([0,2,1,3]);OP=np.array(OPP)      # directions in clockwise order, so a turn is a difference
# arm: movement memory used, code for moves, how it reaches other sites, bistable growth, FADE
ARMS={'place_only':(0,'turn','none',1,0.),'own_site':(1,'turn','none',1,0.),'dilute':(1,'turn','local',0,0.),
      'spread':(1,'turn','local',1,0.),'spread_compass':(1,'abs','local',1,0.),'spread_far':(1,'turn','local',1,.85),
      'spread_unanchored':(1,'turn','local',1,1.),'copied':(1,'turn','copy',1,0.)}
CONDS=('same','moved','turned','mirrored','unrelated','naive')
def place(rng,p,avoid,turn=0,flip=False):
    """Same moves, new spot with no site in common. Returns None if none is found."""
    y,x=p//N,p%N
    if flip:y=-y
    for _ in range(turn):y,x=x,-y
    for _ in range(300):
        q=(y+rng.integers(N))%N*N+(x+rng.integers(N))%N
        if not set(q.tolist())&avoid:return q
def journeys(seed):
    rng=np.random.default_rng([seed,8])
    while True:
        p=route(rng,L);used=set(p.tolist())
        o=dict(same=p,moved=place(rng,p,used),turned=place(rng,p,used,int(rng.integers(1,4))),
               mirrored=place(rng,p,used,int(rng.integers(4)),True),unrelated=place(rng,route(rng,L),used))
        if all(v is not None for v in o.values()):o['naive']=o['moved'];return o
class World(Sheet):
    def __init__(self,C,K,arms,dt):
        super().__init__(C,dt=dt);B=len(C);a=[ARMS[x] for x in arms];self.K=K.copy()
        self.use=np.array([x[0] for x in a],float);self.rel=np.array([x[1]=='turn' for x in a])
        self.copy=np.array([x[2]=='copy' for x in a]);self.D=np.array([D*(x[2]=='local') for x in a],np.float32)[:,None,None,None];self.grow=np.array([x[3] for x in a],np.float32)[:,None,None,None]
        self.fade=np.array([x[4] for x in a]);self.conf=np.zeros((B,N*N));self.flat=self.C.reshape(B,4,-1);z=(B,N*N);self.X=np.zeros((B,4,N*N))
        self.arr=np.full(z,-1);self.ctx=np.zeros(z,int);self.wait=np.full(z,np.nan);self.seen=np.full(z,-1e9)
        self.elig=np.zeros((B,4,N*N));self.key=np.full((*z,2),-1);self.by=np.zeros(z);self.tally=np.zeros((B,3));self.clock=0.
    def drift(self,T):
        """The slow local law: dK = R [K(K-a)(1-K) + D lap K]."""
        act=np.nonzero(self.K.any((0,1)).reshape(-1))[0]
        if not len(act):return
        k=self.K.reshape(*self.K.shape[:2],-1)[:,:,act].reshape(len(self.K),N,N,-1)
        for _ in range(round(T/SLOW)):
            lap=np.roll(k,1,1)+np.roll(k,-1,1)+np.roll(k,1,2)+np.roll(k,-1,2)-4*k
            k=np.clip(k+SLOW*R*(self.grow*k*(k-A0)*(1-k)+self.D*lap),0,1)
        self.K.reshape(*self.K.shape[:2],-1)[:,:,act]=k.reshape(len(k),N*N,-1)
    def move(self,b,s,d):
        """What a step in direction d out of s is, given how s was reached. -1 if s has no history to turn from."""
        a=self.arr[b,s];t=(POS[d]-POS[a])%4
        return np.where(self.rel[b],np.where(a<0,-1,t),d)
    def arrive(self,b,j,w,touched):
        """Site j was set off. w (n,4) is how strongly each neighbour was driving it. Take over its recent moves."""
        ok=w.max(1)>.05;d=w.argmax(1);s=NB[d,j];m=self.move(b,s,d);c=self.ctx[b,s]
        self.key[b,j]=np.where((ok&(m>=0))[:,None],np.column_stack([c,m]),-1)
        self.ctx[b,j]=np.where(ok,np.where(m>=0,(c*5+m+1)%125,0),0);self.arr[b,j]=np.where(ok,d,-1)
        self.conf[b,j]=1. if touched else self.conf[b,s]*self.fade[b]
        self.tell(b,j)
    def tell(self,b,s):
        for d in range(4):
            j=NB[OP[d],s];m=self.move(b,s,np.full(len(s),d));self.X[b,d,j]=np.where(m>=0,self.K[b,j,self.ctx[b,s],m],0)*self.use[b]*self.conf[b,s]
    def teach(self,b,j,f):
        k=self.key[b,j];i=k[:,0]>=0;b,j,k=b[i],j[i],k[i];new=f(self.K[b,j,k[:,0],k[:,1]],i);self.K[b,j,k[:,0],k[:,1]]=new
        for q in np.nonzero(self.copy[b])[0]:self.K[b[q],:,k[q,0],k[q,1]]=new[q]
    def strengthen(self,b,s,ev):
        h=self.flat[b,:,s]*np.exp(ETA*ev);self.flat[b,:,s]=h*S/h.sum(1,keepdims=True)
    def go(self,touch,hold):
        rn=nb(self.r).reshape(len(self.C),4,-1);b=np.nonzero(touch>=0)[0];s=touch[b]
        if len(b):
            self.seen[b,s]=self.t;ok=~np.isnan(self.wait[b,s]);self.tally[b[ok],0]+=1;self.tally[b[~ok],1]+=1
            n,m=b[~ok],s[~ok]
            if len(n):self.strengthen(n,m,rn[n,:,m]);self.arrive(n,m,rn[n,:,m],True)
            n,m=b[ok],s[ok]
            if len(n):self.strengthen(n,m,self.elig[n,:,m]);self.wait[n,m]=np.nan;self.conf[n,m]=1.;self.tell(n,m)
            self.teach(b,s,lambda k,i:k+RATE*(1-k))
        before=len(self.events);vn=nb(self.v).reshape(rn.shape)
        push=S*(self.X*np.maximum(vn-self.v.reshape(len(self.v),1,-1),0)).sum(1).reshape(self.v.shape)
        self.step(hold,learn=False,energy=False);self.v+=self.dt*push
        if len(self.events)>before:
            e=self.events[-1];b=e[:,1].astype(int);s=e[:,2].astype(int);own=self.t-self.seen[b,s]>12;b,s=b[own],s[own]
            if len(b):
                ev=rn[b,:,s];c=self.flat[b,:,s]*ev;x=S*self.X[b,:,s]*ev;tot=c+x
                new=np.isnan(self.wait[b,s])&(tot.sum(1)>0);b,s,ev,c,x,tot=b[new],s[new],ev[new],c[new],x[new],tot[new]
                if len(b):
                    self.wait[b,s]=self.t;self.elig[b,:,s]=tot/tot.sum(1,keepdims=True)*ev.max(1,keepdims=True)
                    self.by[b,s]=x.sum(1)/tot.sum(1);self.arrive(b,s,tot/S,False)
        late=self.t-self.wait>WAIT
        if late.any():
            b,s=np.nonzero(late);self.tally[b,2]+=1;self.wait[b,s]=np.nan;share=self.by[b,s]
            g=self.elig[b,:,s];w=g/np.maximum(g.sum(1,keepdims=True),1e-9);pull=(RHO*(1-share)*(w*w).sum(1))[:,None]
            self.flat[b,:,s]+=pull*(S/4-self.flat[b,:,s]);self.teach(b,s,lambda k,i:k*(1-RHO*share[i]))
        self.clock+=self.dt
        if self.clock>=5*SLOW-1e-9:self.clock=0.;self.drift(5*SLOW)
    def one_pass(self,P):
        B=len(P);self.tally[:]=0;no=np.full(B,-1)
        for j in range(L):
            hold=np.zeros((B,N*N));hold[np.arange(B),P[:,j]]=1;hold=hold.reshape(B,N,N)
            for q in range(round(HOP/self.dt)):self.go(P[:,j] if q==0 else no,hold if q<round(1/self.dt) else None)
        for q in range(round(GAP/self.dt)):self.go(no,None)
        return self.tally.astype(int).copy()
def job(a):
    seeds,rest,dt=a;names=list(ARMS);J=[journeys(s) for s in seeds];n=len(seeds);B=n*len(names);rows=[]
    arms=[x for x in names for _ in seeds];P=np.tile([j['same'] for j in J],(len(names),1));K0=np.zeros((B,N*N,125,4),np.float32)
    w=World(naive(B),K0,arms,dt)
    for k in range(PRACTICE):
        t=w.one_pass(P);rows+=[[rest,arms[b],seeds[b%n],'practice',k,*t[b],0.] for b in range(B)]
    if rest:w.drift(rest)
    C=np.concatenate([naive(B) if c=='naive' else w.C for c in CONDS]);K=np.concatenate([K0 if c=='naive' else w.K for c in CONDS])
    Q=np.concatenate([np.tile([j[c] for j in J],(len(names),1)) for c in CONDS]);cover=(K>.5).any((2,3)).mean(1)
    u=World(C,K,arms*len(CONDS),dt);del K,C
    for k in range(TEST):
        t=u.one_pass(Q);rows+=[[rest,arms[i%B],seeds[i%B%n],CONDS[i//B],k,*t[i],round(float(cover[i]),3)] for i in range(len(Q))]
    return rows
if __name__=='__main__':
    out,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);dt=float(sys.argv[4]) if len(sys.argv)>4 else .1
    s=list(range(a,z+1));t=time.time();jobs=[(s[i:i+2],r,dt) for i in range(0,len(s),2) for r in RESTS]
    with Pool(4) as p:rows=sum(p.map(job,jobs,chunksize=1),[])
    with open(out,'w') as f:w=csv.writer(f);w.writerow('rest arm seed journey pass prepared unprepared false cover'.split());w.writerows(rows)
    print('seconds',round(time.time()-t))
