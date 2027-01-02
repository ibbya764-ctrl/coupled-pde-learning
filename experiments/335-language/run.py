"""python run.py out.csv first last"""
import sys,time,numpy as np,pandas as pd
from multiprocessing import Pool
from senses import *
from words import *
from find import *
STEPS=14;CHILD=500;LESSON=120;SHARED=60;COURSE=30;SHORT=10
def kinds(r):
    """a world's kinds of happening: five ways for change to follow change, and none"""
    P=lambda p:(2*np.cos(2*np.pi/p),-1.);return [(r.uniform(.9,.97),0.),(-r.uniform(.9,.97),0.),P(r.uniform(3.6,4.6)),P(r.uniform(6,7.5)),P(r.uniform(12,16)),None]
def happen(r,rel,d,n=STEPS):
    if rel is None:return .35*r.normal(0,1,(n,d))
    a,b=rel;q=.12 if b else np.sqrt(1-a*a);x=list(r.normal(0,1,(2,d)))
    for _ in range(n-2):x.append(a*x[-1]+b*x[-2]+r.normal(0,q,d))
    return .35*np.array(x[:n])
def order(r,n,T):
    k=[int(r.integers(6))]
    for _ in range(n-1):k.append(int(r.choice(6,p=T[k[-1]])))
    return k
class Ear:
    """a sense that listens: at every step it starts from its usual law, so that what it reads is what it met and not what it expected"""
    def __init__(e,sense,seed):e.sense=sense;e.s,e.g,e.v=ordinary(sense,seed);e.r=np.random.default_rng([seed,sense.d,3350])
    def meet(e,k,K,n=STEPS):x=happen(e.r,K[k],e.sense.d,n);d=e.sense.unfold(e.r,x,e.v);e.v=d['v'][-1];return d
    def hear(e,d,n=STEPS):
        y=[];p=[]
        for t in range(n):e.g.set(e.s,np.zeros(e.sense.d),1.);e.s.live(cut(d,t),learn=False);p.append(e.s.pred.copy());y.append(e.g.up(e.s)[0])
        return np.array(y),np.concatenate(p)
base=lambda W:(W.pi+.02)/(W.pi+.02).sum()
def read(W,y,prior=None):
    W=W.copy();W.prior=base(W) if prior is None else prior;W.begin()
    for x in y:W.step(x)
    return W.belief()
def follow(u):return sum(np.outer(x,y) for x,y in zip(u[:-1],u[1:]))+.01
def f(seed):
    r=np.random.default_rng([seed,335]);K=kinds(r);T0=r.dirichlet(np.full(6,.4),6)*.9+.1/6;c=r.permutation(6);T=np.full((6,6),.1/6);T[c,np.roll(c,-1)]+=.9;S={};out=[]
    for sense in(Wind,Sound):                                             # a childhood for each, apart from each other, in the same world
        e=Ear(sense,seed);k=np.array(order(r,CHILD,T0));W=Words(sense.d,seed=seed);u=grow(W,[e.hear(e.meet(i,K))[0] for i in k]);h=CHILD//2;J=np.array([u[h:][k[h:]==i].sum(0) for i in range(6)])+1e-9;S[sense.__name__]=dict(e=e,W=W,u=u,k=k,J=J,N=follow(u[CHILD//3:]))
        out.append(dict(seed=seed,way=sense.__name__,arm='words',pure=J.max(0).sum()/J.sum(),own=len(set(J.argmax(1)))))
    A,B=S['Wind'],S['Sound'];pairs=[]
    for i in range(SHARED):k=int(r.integers(6));pairs.append((read(A['W'],A['e'].hear(A['e'].meet(k,K))[0]),read(B['W'],B['e'].hear(B['e'].meet(k,K))[0])))
    LS={'shared moments':together(pairs,12,12)+0.};P,cost=alone(A['N'],B['N'],r);LS['nothing shared']=P+1e-4
    T1=r.dirichlet(np.full(6,.4),6)*.9+.1/6;k1=order(r,2*CHILD//3,T1);pool={i:np.flatnonzero(B['k'][CHILD//3:]==i)+CHILD//3 for i in range(6)};u1=np.array([B['u'][r.choice(pool[i])] if len(pool[i]) else B['W'].pi/B['W'].pi.sum() for i in k1]);P1,cost1=alone(A['N'],follow(u1),r);LS['unrelated lives']=P1+1e-4;LS['links shuffled']=LS['shared moments'][:,r.permutation(12)]
    for m,L in LS.items():
        q=L/L.sum(1,keepdims=True);x=(A['J']/A['J'].sum(1,keepdims=True))@q@(B['J']/B['J'].sum(0)).T;out.append(dict(seed=seed,way='links',arm=m,right=np.trace(x)/6,cost={'nothing shared':cost[0],'unrelated lives':cost1[0]}.get(m,np.nan)))
    for s in(A,B):
        p=None;N=np.full((12,12),.02)
        for k in order(r,LESSON,T):
            w=read(s['W'],s['e'].hear(s['e'].meet(k,K))[0])
            if p is not None:N+=np.outer(p,w)
            p=w
        s['lesson']=N/N.sum(1,keepdims=True)
    for way in('wind to sound','sound to wind'):
        X,Y=(A,B) if way=='wind to sound' else(B,A);e=Y['e'];W=Y['W'];M={'no order':None,'lived here':Y['lesson']}
        for m,L in LS.items():
            L=L if way=='wind to sound' else L.T;M[m]=(L/L.sum(0)).T@X['lesson']@(L/L.sum(1,keepdims=True))
        arms=['no order','lived here']+[m+x for m in LS for x in('',' + trust')];G={a:e.s.copy() for a in arms};score={a:np.zeros(2) for a in arms};R={a:[] for a in arms+['listening']};F={a:[] for a in arms};right={a:[] for a in arms};last=None;name=Y['J']/Y['J'].sum(0)
        for k in order(r,COURSE,T):
            d=e.meet(k,K,SHORT);y,p=e.hear(d,SHORT);err=lambda p:wrong(p,d).reshape(SHORT,HOLD).mean(1);R['listening'].append(err(p));b0=base(W);flat=W.copy();flat.prior=np.full(12,1/12);flat.begin()
            for x in y:flat.step(x)
            for a in arms:
                m=M[a.replace(' + trust','')];b=b0 if m is None or last is None else .97*(last@m)+.03/12
                pri=b
                if '+' in a:w=np.exp(score[a]-score[a].max());w/=w.sum();pri=w[0]*b+w[1]*b0;l=np.exp(flat.L-flat.L.max());score[a]=.9*score[a]+np.log([b@l,b0@l])
                V=W.copy();V.prior=pri;V.begin();s=G[a];p=[];q=[]
                if last is not None:right[a].append(name[k]@pri)
                for t in range(SHORT):
                    if t:e.g.set(s,*V.ahead())
                    else:e.g.set(s,np.zeros(e.sense.d),1.)
                    s.live(cut(d,t),learn=False);p.append(s.pred.copy());q.append(((V.ahead()[0]-y[t])**2).mean());V.step(y[t])
                R[a].append(err(np.concatenate(p)));F[a].append(q)
            last=read(W,y)
        for a,v in R.items():v=np.mean(v,0);out.append(dict(seed=seed,way=way,arm=a,early=v[1:4].mean(),late=v[4:].mean(),**(dict(next=np.sqrt(np.mean(F[a],0)[1:4].mean()),expects=np.mean(right[a])) if a in F else {})))
    return out
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:pd.DataFrame(sum(p.map(f,range(int(sys.argv[2]),int(sys.argv[3])+1),chunksize=1),[])).to_csv(sys.argv[1],index=False,float_format='%.5g')
    print('seconds',round(time.time()-t))
