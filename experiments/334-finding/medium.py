"""E332, from E331. Places may share what they know less widely, less where they differ (group), and carried along by their own drift (carry).

E331 wrote: from E329 (it also hands out what it expected, and how wrong it has been, at every moment). A sheet that learns how things change, by one rule at two speeds.

Every place expects an arrow. Every moment:
  1. run ahead   dm/dt = (what the place reads) x (its law), for one moment of inner time, in four steps. A place reads its own arrow and how each of its four
                 neighbours differs from it: ten numbers in, two out, so a law is twenty weights
  2. compare     a few places are touched. What was felt minus what was expected is surprise. It spreads to neighbours through even links (links.py, E324)
  3. adjust      each place keeps evidence about its law, from its own surprises and its trace: how its expectation would differ now, had its law been a little
                 different. Traces travel and are corrected as the expectation is, by reading the four neighbours and taking their laws to be like its own.
                 Evidence evens out with places nearby (WIDE of method.py, E326)
In textbook terms this is joint estimation of state and law (an extended Kalman filter with a real-time recurrent trace), cut up so that each place does its part.
Laws may always shift a little. That is the quick part. The slow part watches the quick law and keeps two things: the law it has mostly had, and in which ways,
together, its weights have had to differ from it. The quick law may then shift in those ways, and hardly in others
(pull=True also leans it back towards the usual law).
Nobody tells the sheet when the world switches, how many kinds of change there are, or which.
"""
import numpy as np
from numba import njit
from links import M,N,NOISE,LEAK,A,B,LN,matrix
from method import WIDE,SIDE
import world
ONE=np.zeros((M,M));ONE[np.arange(M)[None].repeat(4,0),SIDE]=.2;ONE[np.arange(M),np.arange(M)]=.2;READ=10;D=2*READ;INNER=4;BORN=.05;LOUD=4.
EVEN=np.linalg.inv(matrix(np.ones(LN),np.ones(LN)));EVEN=EVEN/EVEN[0,0]                            # how a correction spreads through even links
@njit(cache=True)
def _inverse(X,V,L):
    """of a symmetric positive matrix"""
    n=X.shape[0]
    for j in range(n):
        s=X[j,j]
        for k in range(j):s-=L[j,k]*L[j,k]
        d=np.sqrt(s);L[j,j]=d
        for i in range(j+1,n):
            s=X[i,j]
            for k in range(j):s-=L[i,k]*L[j,k]
            L[i,j]=s/d
    for j in range(n):
        L[j,j]=1/L[j,j]
        for i in range(j+1,n):
            s=0.
            for k in range(j,i):s-=L[i,k]*L[k,j]
            L[i,j]=s/L[i,i]
    for i in range(n):
        for j in range(i+1):
            s=0.
            for k in range(i,n):s+=L[k,i]*L[k,j]
            V[i,j]=s;V[j,i]=s
@njit(cache=True)
def _ahead(m,w,F,tr,side,loud):
    """one moment of inner time. F: what each place read on the way. tr: how much each place's expectation would differ now, had its law differed a little"""
    G=len(w);F[:]=0.;M_=len(m);f=np.empty((M_,10));new=np.empty((M_,2,20));W=np.empty((5,2,2))
    for _ in range(4):
        for p in range(M_):
            f[p,0]=m[p,0];f[p,1]=m[p,1]
            for k in range(4):
                q=side[k,p];f[p,2+2*k]=m[q,0]-m[p,0];f[p,3+2*k]=m[q,1]-m[p,1]
        for p in range(M_):                                                                       # traces travel by the same law
            g=p if G>1 else 0
            for o in range(2):
                for c in range(2):
                    a=w[g,2*c+o]
                    for k in range(4):W[1+k,c,o]=w[g,2*(2+2*k+c)+o]/4;a-=w[g,2*(2+2*k+c)+o]
                    W[0,c,o]=a/4
            for o in range(2):
                for j in range(20):new[p,o,j]=tr[p,o,j]+W[0,0,o]*tr[p,0,j]+W[0,1,o]*tr[p,1,j]
                for k in range(4):
                    q=side[k,p];a=W[1+k,0,o];b=W[1+k,1,o]
                    for j in range(20):new[p,o,j]+=a*tr[q,0,j]+b*tr[q,1,j]
                for i in range(10):new[p,o,2*i+o]+=f[p,i]/4
        tr[:]=new
        for p in range(M_):
            g=p if G>1 else 0
            for o in range(2):
                s=0.
                for i in range(10):s+=f[p,i]*w[g,2*i+o]
                m[p,o]+=s/4
            for i in range(10):F[p,i]+=f[p,i]/4
            a=np.sqrt(m[p,0]**2+m[p,1]**2)
            if a>loud:m[p,0]*=loud/a;m[p,1]*=loud/a
@njit(cache=True)
def _share(pack,pk,w,link,side,steps,group,carry,metric):
    """What places know evens out through their four links. group: the more two neighbours' laws differ (in the ways laws do), the less passes between them.
    carry: what a place knows is also carried along by the drift in its own law"""
    M_=len(w);d=np.empty(20)
    if carry:                                                                                     # from the side it comes from
        pk[:]=pack
        for p in range(M_):
            vy=0.;vx=0.
            for c in range(2):
                i=2*(2+2*0+c)+c;vy+=(w[p,i]-w[p,i+4])/2;vx+=(w[p,i+8]-w[p,i+12])/2
            vy=min(1.,max(-1.,vy));vx=min(1.,max(-1.,vx))
            qy=side[0,p] if vy>0 else side[1,p];qx=side[2,p] if vx>0 else side[3,p];a=abs(vy);b=abs(vx);s=max(1.,a+b);a/=s;b/=s
            for j in range(pack.shape[1]):pk[p,j]=(1-a-b)*pack[p,j]+a*pack[qy,j]+b*pack[qx,j]
        pack[:]=pk
    for k in range(4):
        for p in range(M_):
            s=0.
            if group>0:
                q=side[k,p];d[:]=w[p]-w[q]
                for i in range(20):
                    for j in range(20):s+=d[i]*metric[i,j]*d[j]
            link[k,p]=.2*(.05+.95*np.exp(-group*s))
    for _ in range(steps):
        for p in range(M_):
            a=link[0,p]+link[1,p]+link[2,p]+link[3,p]
            for j in range(pack.shape[1]):pk[p,j]=(1-a)*pack[p,j]
            for k in range(4):
                q=side[k,p];b=link[k,p]
                for j in range(pack.shape[1]):pk[p,j]+=b*pack[q,j]
        pack[:]=pk
@njit(cache=True)
def _live(v,at,z,care,since,m,tr,traces,w,V,mean,ways,P,stress,hh,age,mix,side,even,wide,near,steps,group,carry,crowd,metric,shift,pull,agree,yields,floor,born,slow,when,slowest,loud,learn,err,path,wrong,pred,doubt):
    """shift: how much of the ways is opened every moment. slow: the quick law shifts in the ways it has had to (else in every way alike).
    when: told of every switch (and then starts afresh from the usual law). age: how long the slow part has been watching."""
    n=len(at);T=at.shape[1];G=len(w);link=np.empty((4,len(m)));pk=np.empty((G,230));X=np.empty((G,20,20));e_=np.zeros((G,20));L=np.zeros((20,20));F=np.empty((len(m),10));O=np.empty((G,20,20));pack=np.empty((G,230));d=np.empty(20);old=np.empty(20)
    for t in range(n):
        for g in range(G):                                                                        # the ways in which this place's law may shift
            for i in range(20):
                for j in range(20):O[g,i,j]=ways[g,i,j] if slow else 0.
                O[g,i,i]+=floor if slow else born
            if mix is not None:O[g]=mix@O[g]@mix.T
        new=when and since[t]==0
        for g in range(G):
            h=1. if new else min(.5,shift*np.exp(hh[g]))
            if yields and not new:
                for i in range(20):
                    for j in range(20):O[g,i,j]+=yields/h*stress[g,i]*stress[g,j]
            a=1-h if pull else 1.
            for i in range(20):
                if new:w[g,i]=mean[g,i] if slow else 0.
                elif pull:w[g,i]=(mean[g,i] if slow else 0.)+np.sqrt(a)*(w[g,i]-(mean[g,i] if slow else 0.))
                for j in range(20):X[g,i,j]=a*V[g,i,j]+h*crowd*O[g,i,j]
            _inverse(X[g].copy(),X[g],L);e_[g]=X[g]@w[g]
            if traces:                                                                            # the more freely a law may shift, the less old traces say about the law of now
                keepg=V[g]@X[g]
                for p in range(g if G>1 else 0,g+1 if G>1 else len(m)):tr[p]=tr[p]@keepg
        _ahead(m,w,F,tr,side,loud)
        pred[t]=m;doubt[t]=P;s=0.
        for p in range(len(m)):s+=(m[p,0]-v[t,p,0])**2+(m[p,1]-v[t,p,1])**2
        err[t]=np.sqrt(s/2/len(m))
        if T:
            a_=at[t];K=np.empty((T,T));S=np.empty((T,2));q=np.sqrt(P)
            for i in range(T):
                S[i]=z[t,i]-m[a_[i]]
                for j in range(T):K[i,j]=q[a_[i]]*even[a_[i],a_[j]]*q[a_[j]]+(NOISE**2/care[t,i] if i==j else 0.)
            for i in range(T):                                                                    # evidence, at the places that were touched
                p=a_[i];g=p if G>1 else 0;r=(NOISE**2+P[p])/care[t,i]
                if not traces:
                    tr[p]=0.
                    for o in range(2):
                        for k in range(10):tr[p,o,2*k+o]=F[p,k]
                for o in range(2):
                    y=S[i,o]
                    for k in range(20):y+=tr[p,o,k]*w[g,k]
                    for k in range(20):
                        b=tr[p,o,k]/r;e_[g,k]+=b*y
                        for l in range(20):X[g,k,l]+=b*tr[p,o,l]
            K=np.linalg.inv(K);gain=np.empty((len(m),T))
            for p in range(len(m)):
                for i in range(T):gain[p,i]=q[p]*even[p,a_[i]]*q[a_[i]]
            gain=gain@K;m+=gain@S
            if traces:
                ta=np.empty((T,40))
                for i in range(T):
                    for j in range(20):ta[i,j]=tr[a_[i],0,j];ta[i,20+j]=tr[a_[i],1,j]
                down=gain@ta
                for p in range(len(m)):
                    for j in range(20):tr[p,0,j]-=down[p,j];tr[p,1,j]-=down[p,20+j]
            num=np.zeros(len(m));den=np.zeros(len(m))
            for i in range(T):num[a_[i]]+=care[t,i]*(S[i,0]**2+S[i,1]**2)/2;den[a_[i]]+=care[t,i]
            if G>1:num=near@num;den=near@den
            else:num[:]=num.sum();den[:]=den.sum()
            for p in range(len(m)):P[p]=min(1.,max(.05,P[p]+.1*(num[p]/max(den[p],1e-9)-NOISE**2-P[p])))
        if G>1:
            for g in range(G):
                k=0
                for i in range(20):
                    pack[g,k]=e_[g,i];k+=1
                    for j in range(i+1):pack[g,k]=X[g,i,j];k+=1
            if steps==0:pk=near@pack
            else:_share(pack,pk,w,link,side,steps,group,carry,metric)
            for g in range(G):
                k=0
                for i in range(20):
                    e_[g,i]=pk[g,k];k+=1
                    for j in range(i+1):X[g,i,j]=pk[g,k];X[g,j,i]=pk[g,k];k+=1
        for g in range(G):
            old[:]=w[g];_inverse(X[g],V[g],L);w[g]=V[g]@e_[g];d[:]=w[g]-old
            if agree:                                                                             # do its corrections keep the same direction, or cancel out?
                Xd=X[g]@d;Xs=X[g]@stress[g];c=(d@Xs)/np.sqrt((d@Xd)*(stress[g]@Xs)+1e-30);hh[g]=.8*hh[g]+agree*max(0.,c)
            stress[g]=.8*stress[g]+.2*d
            if traces:                                                                            # a changed law also moves the picture to where it would have been
                for p in range(g if G>1 else 0,g+1 if G>1 else len(m)):
                    for o in range(2):
                        for j in range(20):m[p,o]+=tr[p,o,j]*d[j]
        if learn:
            age+=1;c=max(1/age,slowest)
            for g in range(G):
                for i in range(20):d[i]=w[g,i]-mean[g,i]
                for i in range(20):
                    mean[g,i]+=c*d[i]
                    for j in range(20):ways[g,i,j]+=c*(d[i]*d[j]-ways[g,i,j])
            if G>1 and t%10==9:
                mean[:]=wide@mean
                for g in range(G):pack[g,:200]=ways[g].ravel()[:200]
                a1=wide@pack[:,:200].copy()
                for g in range(G):pack[g,:200]=ways[g].ravel()[200:]
                a2=wide@pack[:,:200].copy()
                for g in range(G):
                    for i in range(10):
                        for j in range(20):ways[g,i,j]=a1[g,20*i+j];ways[g,10+i,j]=a2[g,20*i+j]
        for i in range(20):path[t,i]=w[:,i].mean()
        wrong[t]=P.mean()
    return age
class Sheet:
    """arm: sheet, quick (no slow part), shuffled (the same ways, turned at random), reset (no slow part, but told of every switch),
    past_when (slow part, and told of every switch). whole: one law for all places, estimated from all touches at once (an ordinary method)."""
    def __init__(s,arm='sheet',whole=False,shift=.03,pull=False,agree=0.,yields=0.,floor=1e-4,born=.015,slowest=1/1500,loud=LOUD,seed=0,age=100.,traces=True,steps=40,group=0.,carry=False,near=None):
        G=1 if whole else M;s.share=(steps if (group or carry) else 0,group,carry);s.near=(WIDE if steps==40 else np.linalg.matrix_power(ONE,steps)) if near is None else near;s.crowd=1. if whole else 1/(s.near[0]**2).sum();s.m=np.zeros((M,2));s.tr=np.zeros((M,2,D));s.traces=traces;s.w=np.zeros((G,D));s.V=np.tile(np.eye(D)*BORN*s.crowd,(G,1,1));s.mean=np.zeros((G,D));s.ways=np.tile(np.eye(D)*BORN*.3,(G,1,1));s.P=np.ones(M);s.age=age;s.stress=np.zeros((G,D));s.hh=np.zeros(G)
        s.mix=np.linalg.qr(np.random.default_rng([seed,5]).normal(0,1,(D,D)))[0] if arm=='shuffled' else None
        s.o=dict(shift=shift,pull=pull,agree=agree,yields=yields,floor=floor,born=born,slow=arm in('sheet','shuffled','past_when'),when=arm in('reset','past_when'),slowest=slowest,loud=loud)
    def copy(s):
        n=object.__new__(Sheet);n.__dict__.update({k:(v.copy() if isinstance(v,np.ndarray) else v) for k,v in s.__dict__.items()});return n
    def live(s,d,learn=True):
        n=len(d['at']);err=np.empty(n);path=np.empty((n,D));wrong=np.empty(n);s.pred=np.empty((n,M,2));s.doubt=np.empty((n,M));o=s.o
        s.age=_live(d['v'],d['at'],d['z'],np.ones(d['at'].shape) if 'care' not in d else d['care'],d['since'],s.m,s.tr,s.traces,s.w,s.V,s.mean,s.ways,s.P,s.stress,s.hh,float(s.age),s.mix,SIDE,EVEN,WIDE,s.near,*s.share,s.crowd,np.linalg.inv(s.ways.mean(0)+1e-3*np.eye(D)),o['shift'],o['pull'],o['agree'],o['yields'],o['floor'],o['born'],o['slow'],o['when'],o['slowest'],o['loud'],learn,err,path,wrong,s.pred,s.doubt)
        s.path=path;s.wrong=wrong;return err
NEAR=np.linalg.matrix_power(ONE,8)
def told(d,m=None,P=None):
    """given everything but the patterns: both laws, and where the thing is at every moment. Keeps a picture of the thing and one of the ground, also where that is covered.
    The best that these touches allow"""
    m=np.zeros((2,M,2)) if m is None else m.copy();P=np.ones(2) if P is None else P.copy();err=[]
    for t in range(len(d['at'])):
        b=d['thing'][t];at=d['at'][t]
        for k in(0,1):m[k]=world.FRESH*world.move(m[k],d['c'][t,k])
        err.append(np.sqrt(np.mean((np.where(b[:,None],m[0],m[1])-d['v'][t])**2)))
        for k in(0,1):
            i=b[at]==(k==0);a=at[i]
            if len(a):s=d['z'][t][i]-m[k][a];m[k]+=P[k]*EVEN[:,a]@np.linalg.solve(P[k]*EVEN[np.ix_(a,a)]+NOISE**2*np.eye(len(a)),s);P[k]=np.clip(P[k]+.1*(np.mean(s*s)-NOISE**2-P[k]),.05,1.)
    return np.array(err),m,P
class Layers:
    """An ordinary rival that knows there are two: two whole pictures, each with one law, and every place believes the one that explains the touches around it. Each learns from
    the touches in the measure it is believed there. Past as in the sheet"""
    def __init__(s,seed=0,keep=.8,sharp=.3,count=40,least=.02,**o):s.k=keep;s.sh=sharp*count;s.least=least;s.a=[Sheet(whole=True,seed=seed,**o) for _ in range(2)];r=np.random.default_rng([seed,8]);s.L=r.normal(0,.5,(M,2));s.L=8*NEAR@s.L
    def copy(s):n=object.__new__(Layers);n.a=[x.copy() for x in s.a];n.L=s.L.copy();n.k,n.sh,n.least=s.k,s.sh,s.least;return n
    def live(s,d):
        n=len(d['at']);out=[];s.pred=np.empty((n,M,2));s.doubt=np.empty((n,M))
        for t in range(n):
            w=np.exp(s.L-s.L.max(1,keepdims=True));w/=w.sum(1,keepdims=True);q={k:d[k][t:t+1] for k in('v','at','z','since')};at=q['at'][0];e=[];p=0;v=0
            for k,a in enumerate(s.a):
                a.live(dict(q,care=np.maximum(w[at,k],s.least)[None]));r=NOISE**2+a.doubt[0][at];e.append(((q['z'][0]-a.pred[0][at])**2).sum(1)/2/r+np.log(r));p=p+w[:,k:k+1]*a.pred[0];v=v+w[:,k]*a.doubt[0]
            s.L=s.k*s.L-s.sh*(NEAR[:,at]@np.array(e).T);s.pred[t]=p;s.doubt[t]=v;out.append(np.sqrt(((p-q['v'][0])**2).mean()))
        return np.array(out)
