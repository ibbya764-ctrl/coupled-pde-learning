"""E327. The way an experience spreads through the sheet says what kind of experience it is, and so which lesson to use.

The life, links and law of E326 (method.py and links.py are copies). What is new is how a lesson is called back, and where learning is written.
A lesson is a law (how links form) with an impression of its circumstances. Each problem:
  1. 32 touches come in. They spread through the sheet. Each lesson is heeded by how well that spreading fits its impression
  2. 96 more come in. The lesson that fits best learns, both law and impression. If nothing fits, a new lesson is opened at once,
     leaning at first on what all of life has in common
Three ways of sensing the circumstances:
  ring     touches spread through an even sheet, and it listens how steep the spread is along and across, at five moments, and how loud.
           Which of these signs to heed is learned: signs that waver from problem to problem count for little
  settle   touches settle through the sheet as each lesson would have it, and it feels how badly they fit
  far      the stronger control, still no spreading. How alike touches were at one, two, three and four steps along and across, and how loud
  near     the control, no spreading. How alike directly touching neighbours were, along and across. Signs weighed as in ring
"""
from method import *
from method import _x,_y
EV=np.zeros((M,M));EV[np.arange(M),np.arange(M)]=.5
for a in SIDE:EV[np.arange(M),a]+=.125
POW=[np.linalg.matrix_power(EV,t) for t in(0,1,2,4,8)]
def ring(at,z):
    u=np.zeros(M);u[at]=z;o=[]
    for p in POW:
        w=p@u;o+=[np.log(np.mean((w[A[:M]]-w[B[:M]])**2)+1e-9),np.log(np.mean((w[A[M:]]-w[B[M:]])**2)+1e-9)]
    return np.array(o+[np.log(np.mean(u*u)+1e-9)])
def pairs(at,z):v=np.full(M,np.nan);v[at]=z;m=~np.isnan(v[A]+v[B]);return np.nan_to_num(v),m
def near(at,z):
    v,m=pairs(at,z);t=np.clip(v[A]*v[B],-3,3);return np.array([t[:M][m[:M]].mean() if m[:M].any() else .5,t[M:][m[M:]].mean() if m[M:].any() else .5])
DX=np.minimum((_x[:,None]-_x[None])%N,(_x[None]-_x[:,None])%N);DY=np.minimum((_y[:,None]-_y[None])%N,(_y[None]-_y[:,None])%N)
def far(at,z):
    p=np.clip(np.outer(z,z),-3,3);a,b=DX[np.ix_(at,at)],DY[np.ix_(at,at)];o=[]
    for s in(1,2,3,4):
        for m in((a==s)&(b==0),(a==0)&(b==s)):o.append((p[m].sum()+.3*4)/(m.sum()+4))                       # leans on .3 when few pairs
    return np.array(o+[np.log(np.mean(z*z)+1e-9)])
_kh,_kv=[2-2*np.cos(2*np.pi*np.fft.fftfreq(N))]*2
def kind(a):
    """How touches would go together in an even sheet whose neighbours are usually this alike (along, across). Unit size."""
    c=conduct(np.clip(a,0,.97));g=np.fft.ifft2(1/(LEAK+c[0]*_kh[None,:]+c[1]*_kv[:,None])).real;g/=g[0,0];return g[(_y[:,None]-_y[None])%N,(_x[:,None]-_x[None])%N]
def misfit(C,at,z):K=C[np.ix_(at,at)]+NOISE**2*np.eye(len(at));return .5*(z@np.linalg.solve(K,z)+np.linalg.slogdet(K)[1])
class Lesson:
    def __init__(s,d):s.law=Law(1.);s.n=0;s.look={32:np.zeros(d),128:np.zeros(d)};s.p=np.zeros(2);s.q=0.;s.C=None
class Signs:
    """How much each sign usually wavers within one lesson."""
    def __init__(s,d,learned=True):s.S=np.eye(d)*.1*10;s.n=10.;s.d=d;s.learned=learned;s.W=np.linalg.inv(s.S/s.n)
    def add(s,r):
        s.S+=np.outer(r,r);s.n+=1
        s.W=np.linalg.inv(s.S/s.n) if s.learned else np.eye(s.d)*s.d/np.trace(s.S/s.n)
def live(seed,history='ABCA',arm='ring',n=40,quick=.3,slow=.06,carry=.5,new=2.5,fit=8.,looks=4,most=8,learned=True):
    """arm: law (one for the whole of life), told (a lesson for each style, always the right one), ring, settle, near, settle_look (when in doubt, some of the
    32 touches go where the two best lessons disagree most)."""
    P=[np.zeros(LN),np.zeros(LN)];Q=[np.ones(LN),np.ones(LN)];out=[];common=Law(1.);cue=arm.split('_')[0];sense=dict(ring=ring,far=far).get(cue,near);d=dict(ring=11,far=9).get(cue,2);signs={k:Signs(d,learned) for k in(32,128)};L=[];post=np.zeros(0);styles=[]
    for k in range(n*len(history)):
        name=history[k//n];style='A' if name=='C' else name;R=layout(seed,name,(k%n)*4//n);y,at,z=problem((R,np.ones(M),np.random.default_rng([seed,k,7])));at=at.copy();z=z.copy();looked=0
        f=features(*[np.clip(P[i]/np.maximum(Q[i],.05),-1,1) for i in(0,1)]);g=None
        if arm not in('law','told') and L:
            if cue=='settle':
                e=np.array([-misfit(l.C,at[:32],z[:32]) for l in L])
                if arm=='settle_look' and len(L)>1:
                    q=carry*post+np.array([-misfit(l.C,at[:32-looks],z[:32-looks]) for l in L]);o=np.argsort(-q)[:2]
                    if q[o[0]]-q[o[1]]<3:                                                          # in doubt
                        looked=1;read=np.empty(M);read[at]=z;a=at[:32-looks];X=[]
                        for l in(L[o[0]],L[o[1]]):K=l.C[np.ix_(a,a)]+NOISE**2*np.eye(len(a));G=l.C[:,a]@np.linalg.inv(K);X.append((G@z[:32-looks],1-np.einsum('ij,ij->i',G,l.C[:,a])+NOISE**2))
                        (ma,va),(mb,vb)=X;s=(ma-mb)**2*(1/va+1/vb)+va/vb+vb/va;s[a]=-1;b=np.argsort(-s)[:looks];rest=np.array([i for i in at[32-looks:] if i not in set(b)]);at=np.r_[a,b,rest];z=read[at];e=np.array([-misfit(l.C,at[:32],z[:32]) for l in L])
            else:x=sense(at[:32],z[:32]);e=np.array([-.5*(x-l.look[32])@signs[32].W@(x-l.look[32]) for l in L])
            q=carry*post+e;g=np.exp(q-q.max());g/=g.sum()
        v,m=pairs(at[:128],z[:128]);t=np.clip(v[A]*v[B],-3,3)
        if arm=='law':like=common.says(f)
        elif arm=='told':like=(L[styles.index(style)].law if style in styles else common).says(f)
        else:like=common.says(f) if g is None else np.array([l.law.says(f) for l in L]).T@g
        like=np.clip(like,-.97,.97);S=matrix(conduct(like),np.sign(like));err=np.sqrt(np.mean((settle(S,at[:32],z[:32])-y)**2))
        common.learn(f,t,m);h=np.array([t[:M][m[:M]].mean(),t[M:][m[M:]].mean()]);size=((v[A]**2+v[B]**2)/2-NOISE**2)[m].mean();opened=0
        if arm=='told':
            if style not in styles:styles.append(style);L.append(Lesson(d))
            b=styles.index(style)
        elif arm!='law':
            if cue=='settle':e=np.array([-misfit(l.C,at[:128],z[:128]) for l in L])
            else:x=sense(at[:128],z[:128]);r=[x-l.look[128] for l in L];e=np.array([-.5*i@signs[128].W@i for i in r])
            post=carry*post+e if len(L) else np.zeros(0);b=int(np.argmax(post)) if len(L) else -1
            if b<0:odd=True
            elif cue=='settle':own=kind(h/max(size,.2));odd=e[b]<-misfit(own,at[:128],z[:128])-fit                 # its own shape fits much better than any lesson
            else:odd=-2*e[b]/d>new                                                                             # further from every impression than signs usually waver
            if odd and len(L)<most:L.append(Lesson(d));b=len(L)-1;opened=1;post=np.r_[post-post.max() if len(post) else post,0.];post[:-1]-=3
            if len(post):post-=post.max()
        if arm!='law':
            l=L[b];l.law.learn(f,t,m,common)
            if arm!='told':
                if cue!='settle':
                    for c in(32,128):
                        x=sense(at[:c],z[:c])
                        if l.n:signs[c].add((x-l.look[c])*np.sqrt(l.n/(l.n+1)))
                        l.look[c]=(l.look[c]*l.n+x)/(l.n+1)
                l.p+=h;l.q+=size;l.C=kind(l.p/max(l.q,.2*(l.n+1)))
            l.n+=1
        out.append(dict(seed=seed,history=history,arm=arm if learned else arm+'_unweighed',season=k//n+1,k=k%n+1,e=err,lessons=len(L),used=b if arm!='law' else 0,style=style,looked=looked))
        for i,q_ in enumerate((quick,slow)):P[i]+=q_*m*(v[A]*v[B]-P[i]);Q[i]+=q_*m*((v[A]**2+v[B]**2)/2-NOISE**2-Q[i])
    return out
