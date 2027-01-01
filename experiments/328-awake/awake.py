"""E328. Lessons held by the medium itself, and woken by neighbours settling it between them.

World, links, law and the sound of spreading touches are those of E326 and E327 (links.py, method.py, recall.py are copies).
Every place holds the same few slots. A slot is a law (how links form), an impression of its circumstances, and how much it has been used.
What slots hold evens out between neighbours. Each problem:
  1. Touches spread through an even sheet. Each place hears only its own patch: how steep the spread is there, along and across, at five
     moments, and how loud. It compares that with its own impressions
  2. How awake each slot is, g, settles by   dg_k/dt = g_k (fit_k - average fit) + D (neighbours' g_k - g_k),
     so slots compete within a place and wakefulness spreads between places. It starts from what was awake last time
  3. Each place reads its links by its awake slots, and its awake slots learn. The first unused slot fits everything equally badly,
     so it wakes where nothing else fits
"""
from recall import *
import recall
from method import _x,_y
ONE=_one=np.zeros((M,M));_one[np.arange(M)[None].repeat(4,0),SIDE]=.25;_cache={}
def blur(n):
    """n steps of evening out with neighbours"""
    if n not in _cache:_cache[n]=np.linalg.matrix_power(.5*np.eye(M)+.5*ONE,n)
    return _cache[n]
def hear(at,z,patch):
    """The spreading as heard at each place, in its own patch. 11 signs."""
    u=np.zeros(M);u[at]=z;W=blur(patch);o=[]
    for p in POW:
        w=p@u;o+=[np.log(W@(w[A[:M]]-w[B[:M]])**2+1e-4),np.log(W@(w[A[M:]]-w[B[M:]])**2+1e-4)]
    return np.stack(o+[np.log(W@(u*u)+1e-4)],1)
def through(c):
    """wakefulness passes where links are strong, as experience does"""
    w=np.zeros((M,M));w[A,B]=c;w[B,A]=c;w/=1e-9+w.sum(1,keepdims=True);return w
def wake(fit,g,D,time,steps,mode,W=ONE):
    """fit: places x slots. Settles which slot is awake."""
    if mode=='whole':fit=np.repeat(fit.mean(0)[None],M,0);g=np.exp(np.log(g).mean(0))[None].repeat(M,0);g/=g.sum(1,keepdims=True)
    if mode=='alone':D=0.
    dt=time/steps
    for _ in range(steps):
        g=g*np.exp(dt*(fit-fit.max(1,keepdims=True)));g/=g.sum(1,keepdims=True)
        if D and mode!='whole':g=(1-D)*g+D*(W@g)
    return g
class Slots:
    def __init__(s,K,d=11):
        s.K=K;s.FF=np.zeros((K,M,2,NF,NF));s.FT=np.zeros((K,M,2,NF));s.W=np.zeros((K,M,2,NF));s.n=np.zeros((K,M));s.sum={c:np.zeros((K,M,d)) for c in(32,128)}
        s.S={c:np.repeat((np.eye(d)*.5)[None],M,0)*10 for c in(32,128)};s.ns=10.;s.inv={c:np.linalg.inv(s.S[c]/s.ns) for c in(32,128)};s.d=d
    def fit(s,x,c,new):
        """how well what is heard fits each slot, at each place. The first unused slot fits everything equally badly"""
        f=np.full((M,s.K),-1e3);blank=np.zeros(M,int);used=s.n>.5
        for k in range(s.K):
            r=x-s.sum[c][k]/np.maximum(s.n[k],.5)[:,None];f[:,k]=np.where(used[k],-.5*np.einsum('mi,mij,mj->m',r,s.inv[c],r)/(1+1/np.maximum(s.n[k],.5)),-1e3)
        first=np.argmin(used,0);b=~used.all(0);f[np.where(b)[0],first[b]]=-.5*new*s.d;return f
    def learn(s,f,t,m,g,X,common):
        p0=np.eye(NF)*20/M;base=np.zeros(NF);base[2]=1.;age=common.age
        for c in(32,128):                                                                                 # how much each sign wavers within a slot, heard at each place
            for k in range(s.K):
                u=s.n[k]>.5
                if u.any():r=(X[c]-s.sum[c][k]/np.maximum(s.n[k],.5)[:,None])*np.sqrt(g[:,k]*u*s.n[k]/(s.n[k]+1))[:,None];s.S[c]=s.S[c]+r[:,:,None]*r[:,None,:]
            s.S[c]=even(s.S[c])
        s.ns+=1
        for c in(32,128):s.inv[c]=np.linalg.inv(s.S[c]/s.ns)
        for k in range(s.K):
            w=g[:,k]
            if w.max()<.02:continue
            for o in(0,1):F=f[o*M:(o+1)*M]*(m[o*M:(o+1)*M]*w)[:,None];s.FF[k,:,o]+=F[:,:,None]*f[o*M:(o+1)*M][:,None,:];s.FT[k,:,o]+=F*t[o*M:(o+1)*M,None]
            s.FF[k],s.FT[k]=even(s.FF[k]),even(s.FT[k]);s.n[k]=even(s.n[k]+w)
            for c in(32,128):s.sum[c][k]=even(s.sum[c][k]+w[:,None]*X[c])
            c=min(1,LEAN/age);s.W[k]=np.linalg.solve(s.FF[k]+p0+c*common.FF,(s.FT[k]+p0@base+c*common.FT)[...,None])[...,0]
    def says(s,f,g):
        W=np.einsum('mk,kmof->mof',g,s.W);return np.concatenate([np.einsum('mf,mf->m',W[:,o],f[o*M:(o+1)*M]) for o in(0,1)])
def half(seed,number):
    """Which places are of A's kind in a half-and-half layout. The halves lie along or across, anywhere."""
    r=np.random.default_rng([seed,number,328]);p=(_x if r.random()<.5 else _y);return (p+r.integers(N))%N<N//2
def place(seed,name,number):
    """walls, and the style of each place"""
    if name!='X':return layout(seed,name,number),np.full(M,'A' if name=='C' else name)
    h=half(seed,number);a,b=layout(seed,'A',200+number),layout(seed,'B',200+number);R=np.unique(np.where(h,a,b+100),return_inverse=True)[1];return R,np.where(h,'A','B')
recall.layout=lambda seed,name,number=0:place(seed,name,number)[0]
def live(seed,history='ABCA',arm='medium',n=40,K=6,quick=.3,slow=.06,carry=.5,new=1.4,patch=12,D=.5,time=1.,steps=8,links=False):
    """arm: law (one for all of life), told (each place told its style), whole (the same slots, but what is heard is averaged over the whole sheet
    and one choice made for all), alone (each place chooses by itself), medium, store (E327's ring: lessons in a list outside the sheet, one choice for all)."""
    if arm=='store':return [dict(seed=seed,history=history,arm=arm,season=o['season'],k=o['k'],e=o['e'],right=np.nan,far=np.nan,near=np.nan,borders=np.nan,slots=o['lessons']) for o in recall.live(seed,history,'ring')]
    if arm=='alone':time=1.
    P=[np.zeros(LN),np.zeros(LN)];Q=[np.ones(LN),np.ones(LN)];out=[];common=Law(1.);T=Slots(K);g=np.full((M,K),1e-3);g[:,0]=1.;kinds=[];born=np.zeros((K,3))
    for k in range(n*len(history)):
        name=history[k//n];R,sty=place(seed,name,(k%n)*4//n);y,at,z=problem((R,np.ones(M),np.random.default_rng([seed,k,7])));f=features(*[np.clip(P[i]/np.maximum(Q[i],.05),-1,1) for i in(0,1)])
        v,m=pairs(at[:128],z[:128]);t=np.clip(v[A]*v[B],-3,3);X=None;W=through(conduct(np.clip(common.says(f),0,.97))+1e-3) if links else ONE
        if arm=='told':
            for q in np.unique(sty):
                if q not in kinds:kinds.append(q)
            g0=np.stack([(sty==q)*1. for q in kinds]+[np.zeros(M)]*(K-len(kinds)),1);used=T.n>.5;ok=(g0*used.T).sum(1)>.5;g32=g128=g0;X={c:np.zeros((M,T.d)) for c in(32,128)};like=np.where(np.r_[ok,ok],T.says(f,g0),common.says(f))
        elif arm=='law':like=common.says(f)
        else:
            X={c:hear(at[:c],z[:c],patch) for c in(32,128)};s0=np.maximum(g,1e-3)**carry;s0/=s0.sum(1,keepdims=True);g32=wake(T.fit(X[32],32,new),s0,D,time,steps,arm,W)
            u=g32*(T.n.T>.5);c=u.sum(1);like=T.says(f,u)+(1-np.r_[c,c])*common.says(f);g128=wake(T.fit(X[128],128,new),s0,D,time,steps,arm,W)
        like=np.clip(like,-.97,.97);S=matrix(conduct(like),np.sign(like));E=(settle(S,at[:32],z[:32])-y)**2;right=far_=near_=np.nan;regions=np.nan
        if arm not in('law','told'):
            w=g32.argmax(1);a=born[w];ok=a[np.arange(M),['ABO'.index(q) for q in sty]]>.5*a.sum(1).clip(1e-9);right=ok.mean();edge=(sty[SIDE]!=sty).any(0);edge=edge|edge[SIDE].any(0);near_=ok[edge].mean() if edge.any() else np.nan;far_=ok[~edge].mean();regions=np.mean(w[A]!=w[B])
        out.append(dict(seed=seed,history=history,arm=arm,season=k//n+1,k=k%n+1,e=np.sqrt(E.mean()),right=right,far=far_,near=near_,borders=regions,slots=int((T.n.max(1)>.5).sum())))
        common.learn(f,t,m)
        if arm!='law':
            T.learn(f,t,m,g128,X,common);g=g128
            for j,q in enumerate('ABO'):born[:,j]+=g128[sty==q].sum(0)/M
        for i,q_ in enumerate((quick,slow)):P[i]+=q_*m*(v[A]*v[B]-P[i]);Q[i]+=q_*m*((v[A]**2+v[B]**2)/2-NOISE**2-Q[i])
    return out
