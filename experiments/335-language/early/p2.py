"""Small check 2, seeds 1601-: how many shared moments, and none at all (childhood follows an order of its own in both senses). Small check, seeds 1601-: made-up changes only (reading noise .3). Do words form, and do shared moments link them? python p1.py n childhood"""
import sys;sys.path.insert(0,'..')
import numpy as np
from multiprocessing import Pool
from words import *
from find import *
def kinds(r):
    """five ways for change to follow change, and none"""
    P=lambda p:(2*np.cos(2*np.pi/p),-1.);return [(r.uniform(.9,.97),0.),(-r.uniform(.9,.97),0.),P(r.uniform(3.6,4.6)),P(r.uniform(6,7.5)),P(r.uniform(12,16)),None]
def run(r,rel,d,n=14):
    if rel is None:return r.normal(0,1,(n,d))
    a,b=rel;q=.12 if b else np.sqrt(1-a*a);x=list(r.normal(0,1,(2,d)))
    for _ in range(n-2):x.append(a*x[-1]+b*x[-2]+r.normal(0,q,d))
    return np.array(x)
see=lambda r,rel,d:run(r,rel,d)+0
def noisy(r,x):return x+r.normal(0,.3,x.shape)
def order(r,n,T):
    k=[r.integers(6)]
    for _ in range(n-1):k.append(r.choice(6,p=T[k[-1]]))
    return k
def f(seed):
    n=int(sys.argv[2]);r=np.random.default_rng([seed,335]);K=kinds(r);A,B=Words(3,seed=seed),Words(2,seed=seed);o={}
    T0=r.dirichlet(np.full(6,.4),6)*.9+.1/6;ka,kb=order(r,n,T0),order(r,n,T0);ka,kb=np.array(ka),np.array(kb);ua=grow(A,[noisy(r,run(r,K[k],3)) for k in ka]);ub=grow(B,[noisy(r,run(r,K[k],2)) for k in kb]);h=n//2
    for nm,u,k in(('A',ua,ka),('B',ub,kb)):
        J=np.array([u[h:][k[h:]==i].sum(0) for i in range(6)]);o['purity '+nm]=J.max(0).sum()/J.sum();o['kinds with an own word '+nm]=len(set(J.argmax(1)))
    def read(W,x,prior=None):
        W=W.copy();W.prior=(W.pi+.02)/(W.pi+.02).sum() if prior is None else prior;W.begin()
        for y in x:W.step(y)
        return W.belief()
    # shared moments
    pairs=[(lambda k:(read(A,noisy(r,run(r,k,3))),read(B,noisy(r,run(r,k,2)))))(K[r.integers(6)]) for _ in range(100)];LL={f'{m} shared':together(pairs[:m],12,12) for m in(5,10,20,50,100)}
    def follow(u):u=u[len(u)//3:];return sum(np.outer(x,y) for x,y in zip(u[:-1],u[1:]))+.01
    P0,c=alone(follow(ua),follow(ub),r);LL['none shared']=P0+1e-4;LL['none shared, shuffled']=LL['none shared'][:,r.permutation(12)]
    JA=np.array([ua[h:][ka[h:]==i].sum(0) for i in range(6)]);JB=np.array([ub[h:][kb[h:]==i].sum(0) for i in range(6)])
    for m,L in LL.items():q=L/L.sum(1,keepdims=True);x=(JA/JA.sum(1,keepdims=True))@q@(JB/JB.sum(0)).T;o['right link, '+m]=np.trace(x)/6
    # a lesson of order, lived in A or in B
    c=r.permutation(6);T=np.full((6,6),.1/6);T[c,np.roll(c,-1)]+=.9
    def lesson(W,d,m=120):
        N=np.full((12,12),.02);p=None
        for k in order(r,m,T):
            w=read(W,noisy(r,run(r,K[k],d)))
            if p is not None:N+=np.outer(p,w)
            p=w
        return N
    NA,NB=lesson(A,3),lesson(B,2);tr=lambda N:N/N.sum(1,keepdims=True);thr=lambda L:(L/L.sum(0)).T@tr(NA)@(L/L.sum(1,keepdims=True));P={**{'through '+m:thr(L) for m,L in LL.items()},'lived here':tr(NB),'no order':None}
    pr=None;res={k:[] for k in P};last=None
    for k in order(r,60,T):
        x=run(r,K[k],2);y=noisy(r,x)
        for nm,M in P.items():
            W=B.copy();W.prior=(W.pi+.02)/(W.pi+.02).sum() if M is None or last is None else .97*(last@M)+.03/12;W.begin();e=[]
            for t in range(9):W.step(y[t]);e.append(((W.ahead()[0]-x[t+1])**2).mean())
            res[nm].append(e)
        last=read(B,y)
    for nm in P:q=np.mean(res[nm],0);o['err '+nm]=np.sqrt(np.r_[q[:3].mean(),q[3:].mean()])
    return o
if __name__=='__main__':
    with Pool(4) as p:R=p.map(f,range(1601,1601+int(sys.argv[1])))
    for k in R[0]:print(k.ljust(30),np.mean([x[k] for x in R],0).round(3), np.round([np.ravel(x[k])[0] for x in R],2))
