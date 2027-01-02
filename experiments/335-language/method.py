"""E326. A, a conflicting B, then C: A's way of being arranged, in places A never had. Then A again. The sheet of E324 (links.py is a copy).

A layout is a set of lasting walls. Its style is how regions are drawn out: along the sheet (A, C), across it (B), or neither (O).
Links learn a layout, and a layout belongs to its places. One layer deeper sits a law: how a link should be judged from its own
evidence, quick and slow, and from that of the links around it. Each place holds its own copy and copies even out between neighbours.
  links     no law. Each link trusts its own slow evidence (E324)
  law       one law, learned from the whole life
  recent    one law, learned from about the last seven problems
  laws      a recent law, and up to four that were put away. Whichever has lately predicted best is used. The recent law leans on the
            best one put away and departs from it as recent events demand. When it keeps predicting better, doubt builds up. While there
            is doubt the old law stops learning, so that it is not overwritten. Enough doubt, and the recent law is put away as a new one
  no_guard  the same, but the old law goes on learning while in doubt
  album     nothing has to be noticed. Every so often a copy of the recent law is put away and never changed again. Copies are heeded
            by how well each has lately predicted
  recalled  the same copies, each put away with a faint impression of its circumstances: how alike neighbours had been along the sheet
            and across it. A copy is heeded by how well its impression resembles the last few problems
  kept_A    told: uses the law it had at the end of season 1 whenever A's style is met
"""
from links import *
STRETCH=dict(A=4.,C=4.,B=1/4,O=1.)
def layout(seed,name,number=0,regions=8):
    r=np.random.default_rng([seed,'ABCO'.index(name),number,326]);s=STRETCH[name]**.5;
    c=r.uniform(0,N,(regions,2));d=[(s*np.minimum(abs(_y-a),N-abs(_y-a)))**2+(np.minimum(abs(_x-b),N-abs(_x-b))/s)**2 for a,b in c];return np.argmin(d,0)
_y,_x=np.divmod(np.arange(M),N);_at=lambda y,x:(y%N)*N+x%N
# links around a link. 0: beside it, same direction (a wall running on). 1: before and after it in line. 2: the four crossing ones that touch it
H,V=np.arange(M),M+np.arange(M)
AROUND=[np.stack([np.r_[_at(_y-1,_x),M+_at(_y,_x-1)],np.r_[_at(_y+1,_x),M+_at(_y,_x+1)]]),
        np.stack([np.r_[_at(_y,_x-1),M+_at(_y-1,_x)],np.r_[_at(_y,_x+1),M+_at(_y+1,_x)]]),
        np.stack([np.r_[V,H],np.r_[M+_at(_y,_x+1),_at(_y+1,_x)],np.r_[M+_at(_y-1,_x),_at(_y,_x-1)],np.r_[M+_at(_y-1,_x+1),_at(_y+1,_x-1)]])]
NF=9;SIDE=np.stack([_at(_y-1,_x),_at(_y+1,_x),_at(_y,_x-1),_at(_y,_x+1)])
def features(q,s):return np.stack([np.ones(LN),q,s]+[z[a].mean(0) for a in AROUND for z in(q,s)],1)
_one=np.zeros((M,M));_one[np.arange(M)[None].repeat(4,0),SIDE]=.2;_one[np.arange(M),np.arange(M)]=.2;WIDE=np.linalg.matrix_power(_one,40)
def even(t):
    """t: one value per place first. Copies even out with the four neighbours, forty small steps of it."""
    return (WIDE@t.reshape(M,-1)).reshape(t.shape)
KEEP=.95;LEAN=3.
class Law:
    """Slow averages of which evidence went with which outcome, at every place, and the best reading of them."""
    def __init__(s,keep,pull=20.):s.base=np.zeros(NF);s.base[2]=1.;s.keep=keep;s.p0=np.eye(NF)*pull/M;s.FF=np.zeros((M,2,NF,NF));s.FT=np.zeros((M,2,NF));s.bad=None;s.age=0;s.read()
    def read(s,on=None):
        F,T=s.FF+s.p0,s.FT+s.p0@s.base
        if on is not None and on.age:c=min(1,LEAN/on.age);F=F+c*on.FF;T=T+c*on.FT
        s.W=np.linalg.solve(F,T[...,None])[...,0]
    def says(s,f):return np.concatenate([np.einsum('mf,mf->m',s.W[:,o],f[o*M:(o+1)*M]) for o in(0,1)])
    def learn(s,f,t,m,on=None):
        for o in(0,1):F=f[o*M:(o+1)*M]*m[o*M:(o+1)*M,None];s.FF[:,o]=s.keep*s.FF[:,o]+F[:,:,None]*F[:,None,:];s.FT[:,o]=s.keep*s.FT[:,o]+F*t[o*M:(o+1)*M,None]
        s.FF,s.FT=even(s.FF),even(s.FT);s.age+=1;s.read(on)
    def copy(s,keep):n=Law(keep);n.FF,n.FT=s.FF.copy(),s.FT.copy();n.age=min(s.age,1/(1-s.keep) if s.keep<1 else s.age);n.read();n.bad=s.bad;return n
def live(seed,history='ABCA',arm='laws',kinds=4,n=40,touches=128,quick=.3,slow=.06,memory=.8,drift=.02,enough=.25,most=4,every=15,beta=30.,lately=.8,near=.1,glance=.6):
    """kinds: how many layouts of its style a season holds, met one after another."""
    P=[np.zeros(LN),np.zeros(LN)];Q=[np.ones(LN),np.ones(LN)];lay={(c,j):layout(seed,c,j) for c in 'ABCO' for j in range(kinds)};out=[]
    recent=Law(KEEP);store=[Law(1.)];A1=None;doubt=0.;album=[];score=np.zeros(1);now=np.zeros(2);life=np.zeros(2);seen=0.;seen2=0.;looks=[]
    for k in range(n*len(history)):
        name=history[k//n];R=lay[name,(k%n)*kinds//n];y,at,z=problem((R,np.ones(M),np.random.default_rng([seed,k,7])));v=np.full(M,np.nan);v[at[:touches]]=z[:touches];m=~np.isnan(v[A]+v[B]);v=np.nan_to_num(v)
        if k==n:A1=store[0].copy(1.)
        f=features(*[np.clip(P[i]/np.maximum(Q[i],.05),-1,1) for i in(0,1)]);use=-2;b=0
        if arm=='links':like=f[:,2]
        elif arm=='law':like=store[0].says(f)
        elif arm=='recent':like=recent.says(f)
        elif arm=='kept_A':like=(A1 if A1 is not None and name in 'AC' else store[0]).says(f)
        elif arm in('album','recalled'):
            if arm=='recalled':a,c=now/max(seen,1e-9),life/max(seen2,1e-9);score=-np.array([((a-q)**2).sum() for q in(c,*looks)])/2/near**2
            g=np.exp(score-score.max());g/=g.sum();say=np.array([L.says(f) for L in(recent,*album)]);like=g@say;use=int(g.argmax())
        else:
            use=min(range(-1,len(store)),key=lambda i:(recent if i<0 else store[i]).bad or 0);like=(recent if use<0 else store[use]).says(f)
        like=np.clip(like,-.97,.97);S=matrix(conduct(like),np.sign(like));e=np.sqrt(np.mean((settle(S,at[:32],z[:32])-y)**2));same=R[A]==R[B]
        out.append(dict(seed=seed,history=history,arm=arm,n=k+1,season=k//n+1,k=k%n+1,since=k%(n//kinds)+1,e=e,inside=like[same].mean(),wall=like[~same].mean(),use=use,stored=len(store),doubt=doubt))
        if arm!='links':
            t=np.clip(v[A]*v[B],-3,3)
            if arm=='recalled':
                h=np.array([t[:M][m[:M]].mean(),t[M:][m[M:]].mean()]);now=glance*now+(1-glance)*h;seen=glance*seen+1-glance;life=KEEP*life+(1-KEEP)*h;seen2=KEEP*seen2+1-KEEP
                recent.learn(f,t,m)
                if (k+1)%every==0:album.append(recent.copy(1.));looks.append(life/seen2)
            if arm=='album':
                score=lately*score-beta*np.array([((x-t)**2)[m].mean() for x in say]);score-=score.max();recent.learn(f,t,m)
                if (k+1)%every==0:album.append(recent.copy(1.));score=np.append(score,score[0])
            err=[]
            for L in(recent,*store):
                er=((L.says(f)-t)**2)[m].mean();L.bad=er if L.bad is None else memory*L.bad+(1-memory)*er;err.append(er)
            b=min(range(len(store)),key=lambda i:store[i].bad)
            if arm in('laws','no_guard'):
                doubt=max(0.,doubt+(err[1+b]-err[0])-drift)
                if doubt>enough and len(store)<most:store.append(recent.copy(1.));doubt=0.;b=len(store)-1
            if arm!='laws' or doubt<enough/3:store[b].learn(f,t,m)
            if arm not in('album','recalled'):recent.learn(f,t,m,store[b] if arm in('laws','no_guard') else None)
        for i,q in enumerate((quick,slow)):P[i]+=q*m*(v[A]*v[B]-P[i]);Q[i]+=q*m*((v[A]**2+v[B]**2)/2-NOISE**2-Q[i])
    return out
