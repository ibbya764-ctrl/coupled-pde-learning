"""E334. A thing is what stays together while everything else changes.

The sheet holds two whole pictures of the world, each with one law, learned as before. And it holds a shape: how much every place shows the first picture rather than the second.
Three things make it more than the two laws of E332.
  carried   the shape moves with what it is the shape of. Which picture that is (which lies in front) is not said: both are tried, and the one that foresees better is believed
  kept      old evidence about the shape fades slowly, because a shape that moves along with its thing stays true, also when the law switches
  hidden    a picture goes on running where it is covered, and is only corrected where it shows
"""
import numpy as np
import world
from links import M,N,NOISE
from medium import Sheet,ONE
from method import SIDE
from medium import EVEN
H=dict(shift=.1,floor=1e-3)
SPREAD={n:np.linalg.matrix_power(ONE,n) for n in(1,2,4,8)}
def drift(w):
    """how fast, and where to, a law carries what it acts on"""
    a=w.reshape(10,2);g=lambda k:(a[2+2*k,0]+a[3+2*k,1])/2
    return np.array([sign[0]*(g(2)-g(3)),sign[1]*(g(0)-g(1))])
sign=(1,1)
def carry(L,c):return world.move(np.c_[L,L],[c[0],c[1],0,0])[:,0]
def _signs():
    x=np.arange(M).astype(float);up=x[SIDE[2]].reshape(N,N)[5,5]-x.reshape(N,N)[5,5];le=x[SIDE[0]].reshape(N,N)[5,5]-x.reshape(N,N)[5,5]
    return (1 if up==-1 else -1,1 if le==-N else -1)
sign=_signs()
class Finding:
    def __init__(s,seed=0,keep=.95,sharp=.3,spread=4,most=4.,least=.02,carried=True,border=False,cap=6.,own=1.,pull=0.,tell=(),lock=False,slow=0.,nudge=0.,hold=.9,law=1.,unsure=0.,**o):
        s.a=[Sheet(whole=True,seed=seed,**{**H,**o}) for _ in range(2)];r=np.random.default_rng([seed,8]);x=SPREAD[8]@r.normal(0,1,M);s.L=np.tile(x/x.std(),(2,1));s.front=np.zeros(2);s.off=np.zeros(2);s.p=dict(keep=keep,sharp=sharp,spread=spread,most=most,least=least,carried=carried,border=border,cap=cap,own=own,pull=pull,tell=tell,lock=lock,slow=slow,nudge=nudge,hold=hold,law=law,unsure=unsure);s.D=np.ones((2,M))
    def copy(s):n=object.__new__(Finding);n.a=[x.copy() for x in s.a];n.L=s.L.copy();n.front=s.front.copy();n.off=s.off.copy();n.D=s.D.copy();n.__dict__.update(began=1) if hasattr(s,'began') else None;n.p=dict(s.p);return n
    def shape(s):
        w=np.exp(s.front-s.front.max());w/=w.sum();return w@(1/(1+np.exp(-s.L)))
    def live(s,d):
        p=s.p;n=len(d['at']);out=[];E=SPREAD[p['spread']];E=E/(E[0]@E[0]);s.pred=np.empty((n,M,2));s.doubt=np.empty((n,M));s.shapes=np.empty((n,M));s.said=np.empty(n)
        if 'start' in p['tell'] and not hasattr(s,'began'):s.L[:]=np.where(d['thing'][0],3.,-3.);s.began=1
        for t in range(n):
            if p['carried']:
                for k in(0,1):s.L[k]=carry(s.L[k],d['c'][t,0,:2] if 'drift' in p['tell'] else p["law"]*drift(s.a[k].w[0])+s.off)
            if p['lock']:s.L[1]=s.L[0];s.front[:]=0
            s.L=np.clip(p['keep']*s.L,-p['most'],p['most']);s.L=s.L+p['pull']*(np.tanh(s.L/2)[:,SIDE].mean(1)*p['most']-s.L) if p['pull'] else s.L;b=s.shape();at=d['at'][t];z=d['z'][t]
            if p['border']:b=d['thing'][t].astype(float)
            
            # what each picture expects now: run ahead on a copy, then live with the touches it is responsible for
            ahead=[]
            for a in s.a:
                c=a.copy();c.live({k:(d[k][t:t+1] if k!='at' else at[None,:0]) if k!='z' else z[None,:0] for k in('v','at','z','since')});ahead.append((c.pred[0].copy(),c.doubt[0].copy()))
            if p['unsure']:
                for k in(0,1):s.D[k]=np.clip(.94*carry(s.D[k],drift(s.a[k].w[0]))+.06+.02,.05,1.2);f=(s.D[k]/s.D[k].mean())**p['unsure'];ahead[k]=(ahead[k][0],np.clip(ahead[k][1]*f,.03,1.3))
            lp=np.array([-((z-m[at])**2).sum(1)/2/(NOISE**2+P[at])-np.log(NOISE**2+P[at]) for m,P in ahead]);e=lp[0]-lp[1];g=b[at]
            s.pred[t]=b[:,None]*ahead[0][0]+(1-b)[:,None]*ahead[1][0];s.doubt[t]=b*ahead[0][1]+(1-b)*ahead[1][1];s.shapes[t]=b
            s.said[t]=(lp[1]+np.logaddexp(np.log(np.maximum(g,1e-3))+e,np.log(np.maximum(1-g,1e-3)))).sum()
            post=g if p['border'] else d['thing'][t][at].astype(float) if 'whose' in p['tell'] else g/(g+(1-g)*np.exp(np.clip(-p['own']*e,-30,30)))
            for k,a in enumerate(s.a):a.live(dict(v=d['v'][t:t+1],at=at[None],z=z[None],since=d['since'][t:t+1],care=np.maximum(post if k==0 else 1-post,p['least'])[None]))
            if p['unsure']:
                for k,c in((0,post),(1,1-post)):
                    for j,x in enumerate(at):u=s.D[k]*EVEN[:,x]**2;s.D[k]*=1-c[j]*np.clip(u/(s.D[k][x]+NOISE**2),0,.95)
            f=1/(1+np.exp(-s.L[:,at]));s.front=.99*s.front+np.log(f+(1-f)*np.exp(np.clip(-e,-30,30))).sum(1)*.3
            if p['nudge']:
                G=s.L[0].reshape(N,N);B=1/(1+np.exp(-s.L[0][at]));y=np.clip((post-B),-1,1);gx=-(np.roll(G,-1,1)-np.roll(G,1,1)).ravel()[at]/2;gy=-(np.roll(G,-1,0)-np.roll(G,1,0)).ravel()[at]/2
                h=p['nudge']*np.array([(y*gx).sum(),(y*gy).sum()]);h=np.clip(h,-.5,.5);s.L=np.array([carry(l,h) for l in s.L]);s.off=p["hold"]*s.off+p['slow']*h
            s.L=s.L+p['sharp']*(E[:,at]@np.clip(e,-p['cap'],p['cap']))[None]
            out.append(np.sqrt(((s.pred[t]-d['v'][t])**2).mean()))
        return np.array(out)
class Guesses:
    """Several guesses about what the thing is, living side by side. They are believed by how they have been serving (E331). Now and then the worst is replaced by a variation of the best"""
    def __init__(s,seed=0,many=4,every=5,fade=.9,sure=.3,ways=('swap','laws','move','fresh'),**o):
        s.g=[Finding(seed*100+i,**o) for i in range(many)];s.S=np.zeros(many);s.r=np.random.default_rng([seed,81]);s.q=(every,fade,sure,ways);s.t=0
    def copy(s):n=object.__new__(Guesses);n.g=[x.copy() for x in s.g];n.S=s.S.copy();n.r=np.random.default_rng(s.t);n.q=s.q;n.t=s.t;return n
    def vary(s,x):
        y=x.copy();w=s.q[3][s.r.integers(len(s.q[3]))]
        if w=='swap':y.a=y.a[::-1];y.L=-y.L                                                 # the other one lies in front
        elif w=='laws':
            for k in('w','V'):u,v=getattr(y.a[0],k).copy(),getattr(y.a[1],k).copy();setattr(y.a[0],k,v);setattr(y.a[1],k,u)
            for a in y.a:a.tr[:]=0
        elif w=='move':h=s.r.normal(0,1.5,2);y.L=np.array([carry(l,h) for l in y.L])
        elif w=='fresh':
            for a in y.a:a.V[0]=a.V[0]+a.ways[0];a.tr[:]=0                                     # open to another law
        return y
    def live(s,d):
        every,fade,sure,_=s.q;n=len(d['at']);out=np.empty(n);s.pred=np.empty((n,M,2));s.doubt=np.empty((n,M));s.shapes=np.empty((n,M));s.best=np.empty(n,int)
        for t in range(n):
            q={k:v[t:t+1] for k,v in d.items() if k!='end'};w=np.exp(sure*(s.S-s.S.max()));w/=w.sum()
            for x in s.g:x.live(q)
            b=s.best[t]=w.argmax();s.pred[t]=sum(a*x.pred[0] for a,x in zip(w,s.g));s.doubt[t]=sum(a*x.doubt[0] for a,x in zip(w,s.g));s.shapes[t]=s.g[b].shapes[0];out[t]=np.sqrt(((s.pred[t]-d['v'][t])**2).mean())
            s.S=fade*s.S+np.array([x.said[0] for x in s.g]);s.t+=1
            if s.t%every==0:b,c=s.S.argmax(),s.S.argmin();s.g[c]=s.vary(s.g[b]);s.S[c]=s.S[b]-2
        return out
    def forget(s):
        """the same laws and pictures, but no idea of a shape"""
        for i,x in enumerate(s.g):y=SPREAD[8]@s.r.normal(0,1,M);x.L[:]=y/y.std();x.off[:]=0
        return s
    def half(s):
        """blind to what it covers: what does not show is forgotten, each picture where the other shows"""
        for x in s.g:
            b=x.shape()
            for a,c in zip(x.a,(b,1-b)):a.m*=(c>.5)[:,None]
        return s
