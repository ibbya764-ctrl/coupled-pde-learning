"""E322. In what respect are two things alike? Lessons told at four levels, from the most literal to the most abstract.

A domain is a sequence of L values met again and again with noise: beats of a rhythm, loudness, places along a path.
values       it goes 3, 5, 9                     holds only if the new domain is literally the same
steps        up 2, then up 4                     holds after a shift
proportions  the second step is twice the first  holds after a shift and a change of scale
rule         each step is twice the last         holds for a different sequence made the same way
Each level turns an old lesson into a forecast of the next value here. Forecasts compete by how well they have done.
"""
import numpy as np
L=8;MEET=4;NOISE=.15;LEVELS=('values','steps','proportions','rule');KINDS=LEVELS+('nothing','mixed','bent')
def motif(r):return np.cumsum(r.normal(0,1,L))+r.normal(0,2)
def rulemotif(r,ab):
    x=[0,*r.normal(0,1,2)];x=[x[0],x[1],x[1]+x[2]]
    while len(x)<L:x.append(x[-1]+ab[0]*(x[-1]-x[-2])+ab[1]*(x[-2]-x[-3]))
    x=np.array(x);d=np.diff(x);return (x-x.mean())/max(d.std(),.2)+r.normal(0,2)
def somerule(r):
    """A rule for the next step that neither dies out nor explodes."""
    th=r.uniform(.5,2.8);g=r.uniform(.92,1.05);return 2*g*np.cos(th),-g*g
def world(seed,kind,D=16,families=3):
    """D domains in order. Each new one resembles one of a few families, in the respect named by kind."""
    r=np.random.default_rng([seed,KINDS.index(kind),322]);fam=[(motif(r),somerule(r)) for _ in range(families)];out=[]
    for d in range(D):
        f=int(r.integers(families));k=kind if kind!='mixed' else LEVELS[int(r.integers(4))]
        m,ab=fam[f];sc=np.exp(r.normal(0,.6));of=r.normal(0,2)
        if kind=='mixed':base=rulemotif(np.random.default_rng([seed,f,9]),ab);m=base
        if k=='values':x=m.copy()
        elif k=='steps':x=m+of
        elif k=='proportions':x=(m-m.mean())*sc+of
        elif k=='rule':x=rulemotif(r,ab)*1.
        elif k=='bent':z=(m-m.mean())/m.std();x=np.exp(r.uniform(.5,1.2)*r.choice([-1,1])*z);x=(x-x.mean())/np.diff(x).std()+of   # seen through a curved sense, sometimes upside down
        else:x=motif(r)
        if k=='rule':x=(x-x.mean())*sc+of
        out.append(dict(true=x,family=f,level=k,seen=x+r.normal(0,NOISE,(MEET,L))))
    return out
def fitrule(m,ridge=.05):
    d=np.diff(m);A=np.stack([d[1:-1],d[:-2]],1);return np.linalg.solve(A.T@A+ridge*np.eye(2),A.T@d[2:])
def forecast(level,m,ab,x,k):
    """Next value here, from an old lesson m and what has been met so far this time, x[:k]. None when it cannot say."""
    if level=='values':return m[k]
    if level=='steps':return x[k-1]+m[k]-m[k-1] if k>=1 else None
    if level=='proportions':
        if k<2:return None
        a=m[:k]-m[:k].mean();b=x[:k]-x[:k].mean();s=(a@b+.02)/(a@a+.02);return x[k-1]+s*(m[k]-m[k-1])
    return x[k-1]+ab[0]*(x[k-1]-x[k-2])+ab[1]*(x[k-2]-x[k-3]) if k>=3 else None
def live(W,arm,sharp=1.,carry=.5,own=True):
    """arm: scratch, one of LEVELS (only that kind of lesson), all (every level, no memory of which has served), earned (trust in a level
    carries over to the next domain), told (only the level and family that truly apply)."""
    past=[];trust={l:0. for l in LEVELS};out=[]
    for d,dom in enumerate(W):
        names=[('last',None),('own',None)]
        if arm!='scratch':names+=[(l,j) for l in (LEVELS if arm in('all','earned') else [dom['level']] if arm=='told' else [arm]) if l not in('nothing','bent') for j in range(len(past)) if arm!='told' or W[j]['family']==dom['family']]
        n=len(names);score=np.zeros(n);mean=np.zeros(L);prior=np.array([0. if a in('last','own') else trust[a]-np.log(max(1,len(past))) for a,_ in names]);err=np.zeros((MEET,L));gain={l:[] for l in LEVELS}
        for t in range(MEET):
            x=dom['seen'][t]
            for k in range(L):
                f=np.full(n,np.nan)
                for i,(a,j) in enumerate(names):
                    if a=='last':f[i]=x[k-1] if k else 0.
                    elif a=='own':f[i]=mean[k] if t else np.nan
                    else:
                        v=forecast(a,*past[j],x,k);f[i]=np.nan if v is None else np.clip(v,-30,30)
                ok=~np.isnan(f);lw=prior+score;lw=np.where(ok,lw,-np.inf);w=np.exp(lw-lw[ok].max());w/=w.sum();g=(w[ok]*f[ok]).sum();err[t,k]=abs(x[k]-g)
                # loss is bounded, so that one bad miss does not silence a voice for good
                loss=np.minimum(np.abs(np.where(ok,f,g)-x[k])/NOISE/2,6)
                score-=sharp*np.where(ok,loss,min(6,abs(g-x[k])/NOISE/2))
            mean+=(x-mean)/(t+1)
        if arm in('earned',) and d:
            for l in LEVELS:
                b=max([score[i] for i,(a,_) in enumerate(names) if a==l]);trust[l]+=carry*(np.clip(b-max(score[0],score[1]),-8,8)/2-trust[l])
        past.append((mean.copy(),fitrule(mean)));out.append(dict(domain=d,first=err[0].mean(),all=err.mean(),later=err[0,3:].mean(),**{'trust_'+l:trust[l] for l in LEVELS}))
    return out
