"""E301's excitable sheet with one addition: couplings have a slow layer underneath.

C is the working coupling. It learns from each event, and leans back towards M at rate 1/tau_f.
M is what has sunk in. It follows C at rate 1/tau_m. tau_f=inf gives the E301 medium.

State per site: v activity, w recovery, r short trace of v, e stored energy.
State per directed link: C[d] is the coupling INTO a site FROM its neighbour d.
All arrays are (batch, N, N), C is (batch, 4, N, N).
"""
import numpy as np
N=16
SHIFT=[(0,1),(0,-1),(1,0),(-1,0)]           # neighbour d of (y,x) is (y-dy, x-dx)
OPP=[1,0,3,2]
S=.1                                         # total incoming coupling, conserved per site
P=dict(a=.16,eps=.04,tau_r=6.,gain=.05,tau_e=150.,spend=.1,eta=1.,habit=False,tau_f=np.inf,tau_m=np.inf)
def nb(z):
    return np.stack([np.roll(z,s,axis=(-2,-1)) for s in SHIFT],axis=-3)
def naive(B):return np.full((B,4,N,N),S/4)
class Sheet:
    def __init__(self,C,e=None,dt=.1,M=None,**kw):
        self.p={**P,**kw};self.C=C.copy();self.M=(C if M is None else M).copy();self.dt=dt;self.t=0.
        z=np.zeros((len(C),N,N));self.v,self.w,self.r=z.copy(),z.copy(),z.copy()
        self.e=z.copy() if e is None else np.broadcast_to(e,z.shape).copy()
        self.last=np.full(z.shape,-1e9);self.up=np.zeros(z.shape,bool)
        self.events=[]
    def step(self,stim=None,learn=True,energy=True,excitable=True,noise=None):
        p,dt,v=self.p,self.dt,self.v
        vn=nb(v)
        f=4*v*(1-v)*(v-p['a']) if excitable else -4*p['a']*v
        dv=(self.C*(vn-v[:,None])).sum(1)+f-self.w
        if energy:dv=dv+p['gain']*self.e
        new=v+dt*dv
        if noise is not None:new=new+noise
        if stim is not None:new=np.maximum(new,stim)
        if learn:
            # Only real firing teaches. Learning from every rise also learns the jitter (see E303 correction).
            rise=(np.maximum(new-v,0)*(new>.2))[:,None]; rn=nb(self.r)
            if p['habit']:
                self.C=self.C*np.exp(p['eta']*rise*rn);self.C*=S/self.C.sum(1,keepdims=True)
            else:self.C+=p['eta']*rise*(S*rn-self.C*rn.sum(1,keepdims=True))
        if learn:
            gap=self.M-self.C
            self.C+=dt*gap/p['tau_f'];self.M-=dt*gap/p['tau_m']
        self.w+=dt*p['eps']*(v-self.w)
        self.r+=dt*(v-self.r)/p['tau_r']
        if energy:self.e+=dt*((1-self.e)/p['tau_e']-p['spend']*np.maximum(v,0)**3*self.e)
        self.v=new;self.t+=dt
        fire=(new>.5)&~self.up
        self.up=(self.up|fire)&(new>.2)
        if fire.any():
            b,y,x=np.nonzero(fire)
            self.events.append(np.column_stack([np.full(len(b),self.t),b,y*N+x]))
    def take(self):
        out=np.concatenate(self.events) if self.events else np.zeros((0,3))
        self.events=[];return out
NB=nb(np.arange(N*N).reshape(N,N)).reshape(4,-1)     # NB[d,i] is the neighbour index
def route(rng,L):
    """Random non-self-touching path, the thing the medium lives through."""
    while True:
        path=[int(rng.integers(N*N))]
        while len(path)<L:
            opts=[j for j in NB[:,path[-1]] if j not in path and sum(k in path for k in NB[:,j])==1]
            if not opts:break
            path.append(int(rng.choice(opts)))
        if len(path)==L:return np.array(path)
def flow(ev,B,window=12.):
    """Signed flow on directed links: j fired within `window` before i, minus the reverse."""
    F=np.zeros((B,4,N*N));last=np.full((B,N*N),-1e9)
    i=0;t=ev[:,0]
    while i<len(ev):
        k=np.searchsorted(t,t[i],side='right');b=ev[i:k,1].astype(int);s=ev[i:k,2].astype(int)
        for d in range(4):
            lag=t[i]-last[b,NB[d,s]]
            ok=lag<window
            np.add.at(F,(b[ok],d,s[ok]),1)
        last[b,s]=t[i];i=k
    A=F.copy()
    for d in range(4):A[:,d]-=np.stack([F[b][OPP[d],NB[d]] for b in range(B)])
    return A
def cosine(a,b):
    n=np.linalg.norm(a)*np.linalg.norm(b)
    return float((a*b).sum()/n) if n else 0.
def runs(ev,b,path,window=12.):
    """Lengths of uninterrupted in-order passages along `path` in world b, and their durations."""
    pos={int(s):k for k,s in enumerate(path)};open_={};done=[]
    for t,_,s in ev[ev[:,1]==b]:
        k=pos.get(int(s))
        if k is None:continue
        prev=open_.pop(k-1,None)
        if prev and t-prev[2]<window and t>prev[2]:cur=(prev[0]+1,prev[1],t)
        else:
            if prev:done.append(prev)
            cur=(1,t,t)
        if k in open_:done.append(open_[k])
        open_[k]=cur
    done+=open_.values()
    return np.array([(n,t1-t0) for n,t0,t1 in done]).reshape(-1,2)
def live(sheet,paths,passes=8,hop=5.,gap=120.,**kw):
    """Press each site on a path in turn, `passes` times. paths: one per batch member."""
    steps=round(hop/sheet.dt);paths=np.asarray(paths);B=len(paths)
    for _ in range(passes):
        for k in range(paths.shape[1]):
            stim=np.zeros((B,N*N));stim[np.arange(B),paths[:,k]]=1
            stim=stim.reshape(B,N,N)
            for q in range(steps):sheet.step(stim if q<10*round(.1/sheet.dt) else None,energy=False,**kw)
        for _ in range(round(gap/sheet.dt)):sheet.step(energy=False,**kw)
def clear(sheet,e):
    """Keep only the couplings. Everything fast is wiped and energy is reset."""
    return Sheet(sheet.C,e,sheet.dt,**{k:v for k,v in sheet.p.items()})
