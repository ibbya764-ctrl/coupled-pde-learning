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
    def __init__(s,seed=0,keep=.95,sharp=.3,spread=4,most=4.,least=.02,carried=True,border=False,**o):
        s.a=[Sheet(whole=True,seed=seed,**{**H,**o}) for _ in range(2)];r=np.random.default_rng([seed,8]);x=SPREAD[8]@r.normal(0,1,M);s.L=np.tile(x/x.std(),(2,1));s.front=np.zeros(2);s.p=dict(keep=keep,sharp=sharp,spread=spread,most=most,least=least,carried=carried,border=border)
    def copy(s):n=object.__new__(Finding);n.a=[x.copy() for x in s.a];n.L=s.L.copy();n.front=s.front.copy();n.p=dict(s.p);return n
    def shape(s):
        w=np.exp(s.front-s.front.max());w/=w.sum();return w@(1/(1+np.exp(-s.L)))
    def live(s,d):
        p=s.p;n=len(d['at']);out=[];E=SPREAD[p['spread']];E=E/(E[0]@E[0]);s.pred=np.empty((n,M,2));s.doubt=np.empty((n,M));s.shapes=np.empty((n,M))
        for t in range(n):
            if p['carried']:
                for k in(0,1):s.L[k]=carry(s.L[k],drift(s.a[k].w[0])*(1 if k==0 else 1))
            s.L=np.clip(p['keep']*s.L,-p['most'],p['most']);b=s.shape();at=d['at'][t];z=d['z'][t]
            if p['border']:b=d['thing'][t].astype(float)
            q=[np.sqrt(0)]*2;ms=[]
            # what each picture expects now: run ahead on a copy, then live with the touches it is responsible for
            ahead=[];
            for a in s.a:
                c=a.copy();c.live({k:(d[k][t:t+1] if k!='at' else at[None,:0]) if k!='z' else z[None,:0] for k in('v','at','z','since')});ahead.append((c.pred[0].copy(),c.doubt[0].copy()))
            lp=np.array([-((z-m[at])**2).sum(1)/2/(NOISE**2+P[at])-np.log(NOISE**2+P[at]) for m,P in ahead]);e=lp[0]-lp[1];g=b[at]
            s.pred[t]=b[:,None]*ahead[0][0]+(1-b)[:,None]*ahead[1][0];s.doubt[t]=b*ahead[0][1]+(1-b)*ahead[1][1];s.shapes[t]=b
            post=g if p['border'] else g/(g+(1-g)*np.exp(np.clip(-e,-30,30)))
            for k,a in enumerate(s.a):a.live(dict(v=d['v'][t:t+1],at=at[None],z=z[None],since=d['since'][t:t+1],care=np.maximum(post if k==0 else 1-post,p['least'])[None]))
            f=1/(1+np.exp(-s.L[:,at]));s.front=.99*s.front+np.log(f+(1-f)*np.exp(np.clip(-e,-30,30))).sum(1)*.3
            s.L=s.L+p['sharp']*(E[:,at]@np.clip(e,-6,6))[None]
            out.append(np.sqrt(((s.pred[t]-d['v'][t])**2).mean()))
        return np.array(out)
