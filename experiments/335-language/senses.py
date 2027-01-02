"""E333. Two senses that share nothing but time.

Wind   256 places on a 16 x 16 torus, each an arrow. Its law: drift along, drift across, turn (3 numbers). The sheet is that of E329 to E331, with one law for all places
Sound  64 pitches on a ring, each how loud it is in the left and in the right ear. Its law: glide up or down, and swing from ear to ear (2 numbers). The sheet follows the same rule
       (run ahead, compare, adjust, and a slow part that keeps the usual law and the ways laws differ), with 12 weights and 2 neighbours instead of 20 and 4
In both, the law itself changes all the time. HOLD moments make one step of it (4 in E333).
"""
import numpy as np
import world
from medium import Sheet
from links import M
HOLD=8;NOISE=.4;FRESH=.97
class Wind:
    d=3;touches=16
    @staticmethod
    def unfold(r,X,start=None):
        C=np.repeat(X,HOLD,0);n=len(C);v=world.GRAIN@r.normal(0,1,(M,2)) if start is None else start;V=np.empty((n,M,2));at=np.array([r.permutation(M)[:16] for _ in range(n)])
        for t in range(n):v=FRESH*world.move(v,np.r_[C[t],0.])+np.sqrt(1-FRESH**2)*(world.GRAIN@r.normal(0,1,(M,2)));V[t]=v
        return dict(v=V,at=at,z=V[np.arange(n)[:,None],at]+r.normal(0,NOISE,(n,16,2)),since=np.ones(n,int))
    @staticmethod
    def new(seed,past=True):return Sheet(whole=True,seed=seed,**(dict(shift=.15,floor=1e-3)))
    @staticmethod
    def parts(s):return s.w[0],s.V[0],s.mean[0],s.ways[0]
P=64;_i=np.arange(P);_g=np.minimum(_i,P-_i);_h=np.maximum(np.fft.fft(np.exp(-_g**2/2/2.5**2)).real,1e-4);_h=np.fft.ifft(_h).real;_h/=_h[0];RGRAIN=np.linalg.cholesky(_h[(_i[:,None]-_i)%P]+1e-4*np.eye(P));_f=np.fft.fftfreq(P);_f[P//2]=0
def glide(v,c):
    u=np.fft.ifft(np.fft.fft(v,axis=0)*np.exp(-2j*np.pi*_f*c[0])[:,None],axis=0).real;a=c[1];return u@np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])
_L=1.15*np.eye(P)-.5*np.roll(np.eye(P),1,1)-.5*np.roll(np.eye(P),-1,1);REVEN=np.linalg.inv(_L);REVEN/=REVEN[0,0]
class Ring:
    """the same rule for sound"""
    def __init__(s,shift=.15,floor=1e-3):s.m=np.zeros((P,2));s.tr=np.zeros((P,2,12));s.w=np.zeros(12);s.V=np.eye(12)*.05;s.mean=np.zeros(12);s.ways=np.eye(12)*.015;s.P=1.;s.age=100.;s.shift=shift;s.floor=floor
    def copy(s):n=object.__new__(Ring);n.__dict__.update({k:(v.copy() if isinstance(v,np.ndarray) else v) for k,v in s.__dict__.items()});return n
    def read(s,x):return np.concatenate([x,np.roll(x,1,0)-x,np.roll(x,-1,0)-x],1)
    def ahead(s):
        W=s.w.reshape(6,2)
        for _ in range(4):
            f=s.read(s.m);t=s.tr;g=np.einsum('pcj,co->poj',np.concatenate([t,np.roll(t,1,0)-t,np.roll(t,-1,0)-t],1),W)
            for o in(0,1):g[:,o,o::2]+=f
            s.tr=t+g/4;s.m=s.m+f@W/4
        a=np.maximum(np.sqrt((s.m**2).sum(1,keepdims=True))/4,1);s.m=s.m/a
    def live(s,d,learn=True):
        err=[];n=len(d['at']);s.pred=np.empty((n,P,2));s.doubt=np.empty((n,P))
        for t in range(n):
            X=np.linalg.inv(s.V+s.shift*(s.ways+s.floor*np.eye(12)));e=X@s.w;s.tr=s.tr@(s.V@X);s.ahead();s.pred[t]=s.m;s.doubt[t]=s.P;err.append(np.sqrt(((s.m-d['v'][t])**2).mean()));at=d['at'][t];S=d['z'][t]-s.m[at]
            if len(at):
                T=s.tr[at].reshape(-1,12);y=S.ravel()+T@s.w;r=NOISE**2+s.P;e=e+T.T@y/r;X=X+T.T@T/r;K=s.P*REVEN[:,at]@np.linalg.inv(s.P*REVEN[np.ix_(at,at)]+NOISE**2*np.eye(len(at)));s.m=s.m+K@S;s.tr=s.tr-np.einsum('pi,ioj->poj',K,s.tr[at]);s.P=np.clip(s.P+.1*((S**2).mean()-NOISE**2-s.P),.05,1.)
            s.V=np.linalg.inv(X);w=s.V@e;s.m=s.m+s.tr@(w-s.w);s.w=w
            if learn:s.age+=1;c=max(1/s.age,1/1500);q=s.w-s.mean;s.mean=s.mean+c*q;s.ways=s.ways+c*(np.outer(q,q)-s.ways)
        return np.array(err)
class Sound:
    d=2;touches=8
    @staticmethod
    def unfold(r,X,start=None):
        C=np.repeat(X,HOLD,0);n=len(C);v=RGRAIN@r.normal(0,1,(P,2)) if start is None else start;V=np.empty((n,P,2));at=np.array([r.permutation(P)[:8] for _ in range(n)])
        for t in range(n):v=FRESH*glide(v,C[t])+np.sqrt(1-FRESH**2)*(RGRAIN@r.normal(0,1,(P,2)));V[t]=v
        return dict(v=V,at=at,z=V[np.arange(n)[:,None],at]+r.normal(0,NOISE,(n,8,2)),since=np.ones(n,int))
    @staticmethod
    def new(seed,past=True):return Ring()
    @staticmethod
    def parts(s):return s.w,s.V,s.mean,s.ways
class Gate:
    """What the level above sees of a sense: how far its law now is from its usual one, along the few ways it has had to change. Each way counted in its own size"""
    def __init__(g,sense,s,k):
        g.s=sense;w,V,mean,ways=sense.parts(s);e,U=np.linalg.eigh(ways);g.U=U[:,::-1][:,:k]*np.sqrt(e[::-1][:k]);g.mean=mean.copy();g.D=np.linalg.pinv(g.U)
    def up(g,s):w,V,_,_=g.s.parts(s);return g.D@(w-g.mean),np.sqrt(np.trace(g.D@V@g.D.T)/len(g.D))
    def down(g,x):return g.mean+g.U@x
    def set(g,s,x,v):
        """what the level above expects comes down: the part of the law that changes starts from x, with variance v, and the senses take it from there"""
        w,V,_,_=g.s.parts(s);B=np.eye(len(w))-g.U@g.D;n=B@V@B.T+v*g.U@g.U.T+1e-6*np.eye(len(w));w2=g.mean+g.U@x+B@(w-g.mean);s.tr=s.tr@V@np.linalg.inv(n)
        if isinstance(s,Ring):s.w,s.V=w2,n
        else:s.w[0],s.V[0]=w2,n
def cut(d,k):return {n:v[HOLD*k:HOLD*(k+1)] for n,v in d.items()}
def ordinary(sense,seed,stretches=40,hold=8):
    """a life of laws that hold for 32 moments and follow no relation. The sense learns its ways here"""
    r=np.random.default_rng([seed,sense.d,3331]);s=sense.new(seed);X=np.concatenate([np.repeat(r.normal(0,.35,(1,sense.d)),hold,0) for _ in range(stretches)]);d=sense.unfold(r,X);s.live(d);return s,Gate(sense,s,sense.d),d['v'][-1]
def go(s,g,d,steps,above=None,noise=.3):
    """live through the steps of d. above: a level above that expects the next change, None: the sense alone. Returns what the sense expected at every moment, and how unsure it was"""
    p=[];q=[];sure=[]
    for k in range(steps):
        if above is not None and k>0:g.set(s,*above.ahead())
        s.live(cut(d,k),learn=False);p.append(s.pred.copy());q.append(s.doubt.copy())
        if above is not None:above.step(g.up(s)[0],noise);sure.append(1-above.belief()[-1])
    return np.concatenate(p),np.concatenate(q),np.array(sure)
def wrong(p,d):return np.sqrt(((p-d['v'])**2).mean((1,2)))
def trust(d,A,keep=.8,sharp=.3):
    """E331's rule for the whole sheet: believe the view that has lately met less surprise"""
    L=np.zeros(len(A));out=np.empty_like(A[0][0])
    for t in range(len(out)):
        w=np.exp(L-L.max());w/=w.sum();out[t]=sum(x*a[0][t] for x,a in zip(w,A));at=d['at'][t]
        L=keep*L-sharp*np.array([(((d['z'][t]-a[0][t][at])**2).sum(1)/2/(NOISE**2+a[1][t][at])+np.log(NOISE**2+a[1][t][at])).sum() for a in A])
    return out
