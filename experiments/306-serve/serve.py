"""python serve.py out.csv first last [dt]. Does a habit that stops serving let go, and is the old one still there on return?

A site is TOUCHED by the world or fires because neighbours drove it (an EXPECTATION).
Expectation then touch within WAIT: it served. Expectation and no touch: it failed.
"""
import sys,csv,time
from multiprocessing import Pool
from medium import *
L=16;H=L//2;HOP=15.;GAP=160.;WAIT=170.;ETA=1.;RHO=.5
# law: teach = which firings strengthen links; theta = failures forgiven before release (None: never release)
ARMS={'habit_no_release':('all',None),'served_no_release':('touch',None),'release_first_failure':('touch',0.),
      'release_repeated':('touch',1.),'delta_0.1':('delta',.1),'delta_0.3':('delta',.3)}
PHASES=[('A',10),('B',10),('A',5)]
def fork(rng):
    """A and B share their first half and then part."""
    while True:
        A=route(rng,L);p=[int(x) for x in A[:H]];used=set(int(x) for x in A)
        while len(p)<L:
            o=[int(j) for j in NB[:,p[-1]] if int(j) not in p and int(j) not in used and sum(int(k) in used or int(k) in p for k in NB[:,j])==1]
            if not o:break
            p.append(int(rng.choice(o)))
        if len(p)==L:return A,np.array(p)
class World(Sheet):
    def __init__(self,C,arms,dt):
        super().__init__(C,dt=dt);B=len(C);self.arms=arms
        self.touch_all=np.array([ARMS[a][0]=='all' for a in arms]);self.delta=np.array([ARMS[a][1] if ARMS[a][0]=='delta' else 0. for a in arms])
        self.theta=np.array([np.inf if ARMS[a][0]=='delta' or ARMS[a][1] is None else ARMS[a][1] for a in arms])
        self.flat=self.C.reshape(B,4,-1);self.wait=np.full((B,N*N),np.nan);self.elig=np.zeros((B,4,N*N));self.fail=np.zeros((B,4,N*N))
        self.seen=np.full((B,N*N),-1e9);self.tally=np.zeros((B,3))      # prepared, unprepared, false
    def strengthen(self,b,s,ev):
        """ev (n,4): how active each neighbour was just before."""
        D=self.flat[b,:,s];d=self.delta[b][:,None]
        h=D*np.exp(ETA*ev);h*=S/h.sum(1,keepdims=True)
        self.flat[b,:,s]=np.where(d>0,D+d*(S*ev-D*ev.sum(1,keepdims=True)),h)
    def go(self,touch,hold):
        """touch: site per world or -1, at onset only. hold: stimulus image."""
        rn=nb(self.r).reshape(len(self.C),4,-1)
        b=np.nonzero(touch>=0)[0];s=touch[b]
        if len(b):
            self.seen[b,s]=self.t
            ok=~np.isnan(self.wait[b,s]);self.tally[b[ok],0]+=1;self.tally[b[~ok],1]+=1
            self.strengthen(b[~ok],s[~ok],rn[b[~ok],:,s[~ok]])
            g=self.elig[b[ok],:,s[ok]];self.strengthen(b[ok],s[ok],g)
            self.fail[b[ok],:,s[ok]]*=(1-.5*(g>0));self.wait[b,s]=np.nan
        before=len(self.events);self.step(hold,learn=False,energy=False)
        if len(self.events)>before:
            e=self.events[-1];b=e[:,1].astype(int);s=e[:,2].astype(int)
            own=self.t-self.seen[b,s]>12;b=b[own];s=s[own]              # not caused by touch
            ev=rn[b,:,s];c=self.flat[b,:,s]*ev;keep=c.sum(1)>0;b,s,ev,c=b[keep],s[keep],ev[keep],c[keep]
            new=np.isnan(self.wait[b,s]);self.wait[b[new],s[new]]=self.t
            self.elig[b,:,s]=c/c.sum(1,keepdims=True)*ev.max(1,keepdims=True)
            every=self.touch_all[b]|(self.delta[b]>0);self.strengthen(b[every],s[every],ev[every])
        late=self.t-self.wait>WAIT
        if late.any():
            b,s=np.nonzero(late);self.tally[b,2]+=1;self.wait[b,s]=np.nan
            g=self.elig[b,:,s];w=g/np.maximum(g.sum(1,keepdims=True),1e-9);f=self.fail[b,:,s]+w;self.fail[b,:,s]=f
            pull=RHO*np.clip((w*f).sum(1)-self.theta[b],0,1)[:,None]
            pull=np.where(np.isfinite(self.theta[b])[:,None],pull,0)
            self.flat[b,:,s]+=pull*(S/4-self.flat[b,:,s])
def job(a):
    seeds,miss,dt=a;n=len(seeds);names=[x for x in ARMS for _ in seeds];K=len(ARMS);rows=[]
    f=[fork(np.random.default_rng([s,6])) for s in seeds];path={'A':np.tile([x[0] for x in f],(K,1)),'B':np.tile([x[1] for x in f],(K,1))}
    w=World(naive(n*K),names,dt);g=[np.random.default_rng([s,7]) for s in seeds];B=n*K;num=0
    for ph,(name,count) in enumerate(PHASES):
        for k in range(count):
            # sometimes the world simply stops halfway: one failure need not mean it has changed
            stop=np.tile([H if x.random()<miss else L for x in g],K);w.tally[:]=0;P0=path[name]
            for j in range(L):
                t=np.where(j<stop,P0[:,j],-1);hold=np.zeros((B,N*N));i=t>=0;hold[np.nonzero(i)[0],t[i]]=1;hold=hold.reshape(B,N,N)
                for q in range(round(HOP/dt)):w.go(t if q==0 else np.full(B,-1),hold if q<round(1/dt) else None)
            for q in range(round(GAP/dt)):w.go(np.full(B,-1),None)
            D={x:np.array([w.flat[b][NB[:,p[H]]==p[H-1],p[H]][0]/S for b,p in enumerate(path[x])]) for x in 'AB'}
            deep={x:np.array([np.mean([w.flat[b][NB[:,p[m]]==p[m-1],p[m]][0]/S for m in range(H+1,L)]) for b,p in enumerate(path[x])]) for x in 'AB'}
            for b in range(B):
                rows.append([miss,names[b],seeds[b%n],ph,name,k,int(stop[b]==L),*w.tally[b].astype(int),*[round(float(z),4) for z in (D['A'][b],D['B'][b],deep['A'][b],deep['B'][b])]])
            num+=1
    return rows
if __name__=='__main__':
    out,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);dt=float(sys.argv[4]) if len(sys.argv)>4 else .1
    s=list(range(a,z+1));h=(len(s)+1)//2;t=time.time()
    with Pool(4) as p:rows=sum(p.map(job,[(x,m,dt) for m in (0.,.25) for x in (s[:h],s[h:]) if x]),[])
    with open(out,'w') as f:w=csv.writer(f);w.writerow('miss arm seed phase route pass full prepared unprepared false gateA gateB deepA deepB'.split());w.writerows(rows)
    print('seconds',round(time.time()-t))
