"""E333. One level up: a small sheet that sees only how one change follows from the last.

A change is a list of numbers x (how a pattern drifts, turns, glides, swells). Which numbers, and how many, depends on the sense. Each place of this sheet stands for one relation
    next = a (now) + b (before)
which says nothing about the sense: staying, fading, swinging slowly or fast, there and back. Every place runs its own relation ahead, compares and keeps account of its surprise, by the
rule the rest of the sheet follows. habit: how often each place has been right over life. One more place stands for 'no relation'.
"""
import numpy as np
a,b=np.meshgrid(np.linspace(-1.9,1.9,39),np.linspace(-1,.9,20));ok=np.abs(a)<1.02-b;GA,GB=a[ok],b[ok];K=len(GA)
NEAR=np.exp(-((GA[:,None]-GA)**2+(GB[:,None]-GB)**2)/2/.1**2);NEAR/=NEAR.sum(1,keepdims=True)
class Above:
    def __init__(s,habit=None,size=1.,own=.17):s.own=own;s.h=np.r_[np.full(K,.5/K),.5] if habit is None else habit;s.size=size;s.begin()
    def begin(s):s.L=np.log(s.h);s.n=0
    def step(s,y,noise):
        """y: the change as the sense below now takes it to be, and how unsure it is (noise, sd). Returns nothing; belief in s.L"""
        d=len(y);R=noise**2
        if s.n==0:s.m=np.zeros((K,2,d));s.P=np.zeros((K,2,2));s.P[:,0,0]=s.P[:,1,1]=s.size**2
        else:
            m=s.m;s.m=np.stack([GA[:,None]*m[:,0]+GB[:,None]*m[:,1],m[:,0]],1);P=s.P;u=GA*P[:,0,0]+GB*P[:,1,0];v=GA*P[:,0,1]+GB*P[:,1,1];n=np.empty_like(P);n[:,0,0]=u*GA+v*GB+s.own**2;n[:,0,1]=n[:,1,0]=u;n[:,1,1]=P[:,0,0];s.P=n
        V=s.P[:,0,0]+R;e=y-s.m[:,0];V0=s.size**2+R;s.L[:K]-=(e**2).sum(1)/2/V+d/2*np.log(V);s.L[K]-=(y**2).sum()/2/V0+d/2*np.log(V0)
        g=s.P[:,:,0]/V[:,None];s.m=s.m+g[:,:,None]*e[:,None];s.P=s.P-g[:,:,None]*s.P[:,0:1,:];s.L-=s.L.max();s.n+=1
    def belief(s):w=np.exp(s.L-s.L.max());return w/w.sum()
    def ahead(s):
        """the next change it expects, and how unsure it is (variance). 'No relation' expects the usual law, with all its usual spread"""
        w=s.belief();m=np.clip(GA[:,None]*s.m[:,0]+GB[:,None]*s.m[:,1],-4,4);P=s.P;v=GA**2*P[:,0,0]+2*GA*GB*P[:,0,1]+GB**2*P[:,1,1]+s.own**2;e=w[:K]@m;return e,w[:K]@(v+(m**2).mean(1))+w[K]*s.size**2-(e**2).mean()
    def sink(s,habit,c):
        """what was believed at the end of a stretch sinks into habit, and spreads a little to like relations"""
        w=s.belief();w=np.r_[NEAR.T@w[:K],w[K]];return habit+c*(w-habit)
def relation(r,period,rho):t=2*np.pi/period;return 2*rho*np.cos(t),-rho**2
def sequence(r,rel,d,n,size=.35):
    """a run of changes that follows one relation (or none)"""
    if rel is None:return r.normal(0,size,(n,d))
    a,b=rel;x=r.normal(0,size,(2,d));x=list(x)
    for _ in range(n-2):x.append(a*x[-1]+b*x[-2]+r.normal(0,.04,d))
    return np.array(x)
