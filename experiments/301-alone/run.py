"""python run.py out_dir first_seed last_seed    (six worlds per batch, four processes)"""
import sys,csv,time
from multiprocessing import Pool
from medium import *
L=24;SIG=.03;CLOCK=.16;RATES=(1.,.1,.03,.01)
U=S/4
def jitter(rngs,dt):return SIG*dt**.5*np.stack([g.normal(size=(N,N)) for g in rngs])
def alone(C,seeds,T,learn=False,dt=.1,tag=0,jit=True,watch=None,**kw):
    """Wipe the fast state, keep only couplings, give no structured input."""
    ex=kw.pop('excitable',True)
    g=[np.random.default_rng([s,77,tag]) for s in seeds]
    e0=np.stack([x.uniform(0,1,(N,N)) for x in g])
    q=Sheet(C,e0,dt=dt,**kw);rec=[]
    for n in range(round(T/dt)):
        q.step(learn=learn,excitable=ex,noise=jitter(g,dt) if jit else None)
        if watch is not None and n%round(1/dt)==0:rec.append(q.v.reshape(len(C),-1)[np.arange(len(C))[:,None],watch])
    return q,q.take(),np.array(rec)
def passes(ev,b,path,n=12):
    r=runs(ev,b,path);return (int(r[:,0].max()),int((r[:,0]>=n).sum())) if len(r) else (0,0)
def reach(rec,b,k=8,lags=30):
    """Does activity at a route site foretell activity k sites further on, more than k sites back?"""
    z=rec[200:,b]-rec[200:,b].mean(0);z=z/(z.std(0)+1e-12);T=len(z)
    def best(a,c):return max((a[:T-l*4]*c[l*4:]).mean(0).mean() for l in range(1,lags))
    return best(z[:,:-k],z[:,k:])-best(z[:,k:],z[:,:-k])
def bent(C):
    """Undo direction but keep which links were used."""
    D=C.reshape(len(C),4,-1);R=D.copy()
    for d in range(4):R[:,d]=(D[:,d]+D[:,OPP[d]][:,NB[d]])/2
    return R.reshape(C.shape)
def scramble(C,seeds):
    out=C.copy()
    for b,s in enumerate(seeds):
        out[b]=np.random.default_rng([s,5]).permuted(C[b],axis=0)
    return out
def crossing(rng,half=7):
    """Two journeys that share one place and touch nowhere else."""
    while True:
        A=route(rng,2*half+1);X=int(A[half]);used=set(A.tolist())
        free=[int(j) for j in NB[:,X] if j not in used]
        arms=[]
        for start in free:
            p=[X,start];ok=True
            others=used|{z for q in arms for z in q}|set(free)
            while len(p)<half+1:
                o=[int(j) for j in NB[:,p[-1]] if j not in p and j not in others and sum(int(k) in p or int(k) in others for k in NB[:,j])==1]
                if not o:ok=False;break
                p.append(int(rng.choice(o)))
            if not ok:break
            arms.append(p)
        if len(arms)==2:return A,np.array(arms[0][::-1]+arms[1][1:])
def batch(args):
    out,seeds,dt=args;B=len(seeds);rows=[];T=2000.
    def add(exp,arm,b,**m):rows.extend([exp,arm,seeds[b],k,float(v)] for k,v in m.items())
    paths=np.array([route(np.random.default_rng([s,1]),L) for s in seeds])
    s=Sheet(naive(B),dt=dt);live(s,paths);ev=s.take();F=flow(ev,B)
    lived=s.C
    s=Sheet(naive(B),dt=dt);live(s,paths[:,::-1]);back=s.C
    s=Sheet(naive(B),dt=dt);live(s,paths,learn=False);assert np.allclose(s.C,U)
    def score(exp,arms,tag=0,**kw):
        """arms: list of (name, couplings). Stacked, so every arm gets the same wiped state and jitter."""
        K=len(arms);q,e,rec=alone(np.concatenate([c for _,c in arms]),seeds*K,T,dt=dt,tag=tag,watch=np.tile(paths,(K,1)),**kw)
        late=e[e[:,0]>200];G=flow(late,B*K)
        for j,(arm,_) in enumerate(arms):
            for b in range(B):
                i=j*B+b;f,nf=passes(late,i,paths[b]);r,nr=passes(late,i,paths[b][::-1])
                # sync: share of firings that happen in the busiest 5% of time
                h=np.sort(np.histogram(late[late[:,1]==i][:,0],360,(200,2000))[0])[::-1]
                add(exp,arm,b,rate=h.sum()/N/N/1.8,own=cosine(G[i],F[b]),other=np.mean([cosine(G[i],F[a]) for a in range(B) if a!=b]),
                    longest=f,journeys=nf,back_longest=r,back_journeys=nr,sync=h[:18].sum()/max(h.sum(),1),reach1=reach(rec,i,1),reach8=reach(rec,i,8))
    # E301. Is there an inner life at all, and of what kind?
    score('E301',[('rest',lived)],gain=0.,jit=False)
    score('E301',[('energy_only',lived)],gain=CLOCK,jit=False)
    # E302. Whose life is it? Same wiped state and jitter, different couplings.
    mixed=scramble(lived,seeds)
    score('E302',[('lived',lived),('naive',naive(B)),('reversed_history',back),('undirected',bent(lived)),('scrambled',mixed),('swapped',np.roll(lived,1,axis=0))])
    score('E302',[('passive',lived)],excitable=False)
    # E303. Left alone with learning still on, what becomes of it?
    # "scrambled" has the same link strengths but cannot replay, so lived minus scrambled is what replay protects.
    arms=[(n,C0,r) for r in RATES for n,C0 in (('lived',lived),('scrambled',mixed))]+[('naive',naive(B),1.)]
    K=len(arms);C=np.concatenate([c for _,c,_ in arms]);C0=C.copy();eta=np.repeat([r for *_,r in arms],B)[:,None,None,None]
    prev=C0-U
    def probe(C,when):
        _,e,_=alone(C,seeds*K,1000.,dt=dt,tag=10);G=flow(e,B*K)
        for j,(n,_,r) in enumerate(arms):
            for b in range(B):add('E303',f'{n}_rate{r:g}@{when}',b,own=cosine(G[j*B+b],F[b]),longest=passes(e,j*B+b,paths[b])[0])
    probe(C,0)
    for k in range(4):
        C=alone(C,seeds*K,1500.,dt=dt,tag=30+k,learn=True,eta=eta)[0].C
        for j,(n,_,r) in enumerate(arms):
            for b in range(B):
                i=j*B+b
                add('E303',f'{n}_rate{r:g}@{(k+1)*1500}',b,kept=cosine(C[i]-U,C0[i]-U),route=C[i].reshape(4,-1)[:,paths[b][1:]][C0[i].reshape(4,-1)[:,paths[b][1:]].argmax(0),np.arange(L-1)].mean()/S,
                    strength=np.linalg.norm(C[i]-U)/U,same=cosine(C[i]-U,prev[i]))
        prev=C-U
    probe(C,6000)
    # E304. Two journeys lived separately that share one place.
    two=[crossing(np.random.default_rng([x,2])) for x in seeds]
    A=np.array([t[0] for t in two]);Bp=np.array([t[1] for t in two]);h=A.shape[1]//2
    def learnt(*ps):
        s=Sheet(naive(B),dt=dt)
        for _ in range(8):
            for p in ps:live(s,p,passes=1)
        ev=s.take();return s.C,ev
    both,e2=learnt(A,Bp);only,_=learnt(A)
    AB=np.concatenate([A[:,:h+1],Bp[:,h+1:]],1);BA=np.concatenate([Bp[:,:h+1],A[:,h+1:]],1)
    def through(e,b,p):
        """Passages that run through the shared place with at least 3 sites on each side."""
        r=0;sub=p[h-3:h+4]
        x=runs(e,b,sub);return int((x[:,0]==7).sum()) if len(x) else 0
    def cross(arm,e):
        for b in range(B):
            add('E304',arm,b,lived=through(e,b,A[b])+through(e,b,Bp[b]),novel=through(e,b,AB[b])+through(e,b,BA[b]))
    cross('during_experience',e2)
    e=alone(np.concatenate([both,only,naive(B)]),seeds*3,4000.,dt=dt,tag=50)[1]
    for j,arm in enumerate(['both','only_A','naive']):
        x=e[(e[:,1]>=j*B)&(e[:,1]<(j+1)*B)].copy();x[:,1]-=j*B;cross(arm,x)
    return rows
if __name__=='__main__':
    out,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);dt=float(sys.argv[4]) if len(sys.argv)>4 else .1
    seeds=list(range(a,z+1));jobs=[(out,seeds[i:i+6],dt) for i in range(0,len(seeds),6)]
    t=time.time()
    with Pool(4) as p,open(out,'w') as f:
        w=csv.writer(f);w.writerow(['experiment','arm','seed','metric','value'])
        for r in p.imap(batch,jobs):w.writerows(r)
    print('seconds',round(time.time()-t))
