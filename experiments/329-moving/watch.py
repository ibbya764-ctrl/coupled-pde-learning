"""Just watching. No score the sheet knows of. python watch.py out first last

After its life a sheet is left alone. Nothing comes in. Random places stir, the stirrings spread through even links, and the law wanders in the ways it has learned
(one wandering for the whole sheet). Everything here is measured from outside:
  ways     how many ways of changing stand out in what the slow part keeps
  parts    if its ways are turned so that each stays at one level as often as it can, do they match the kinds of change of its world?
  dreams   how much of the change from one moment to the next, in the activity itself, is a drift or a turn of the kind it has lived
  later    thirty more stretches, in which the kind it never met now belongs to the mixtures. Does a fourth way appear, and what of the first three?
"""
import sys,itertools,numpy as np,pandas as pd
from multiprocessing import Pool
import world
from world import move,KINDS,M,N
from medium import Sheet,EVEN,LOUD,D,_ahead
from method import SIDE
def standing(ways):
    """how many ways stand out: where the largest drop is"""
    e=np.sort(np.linalg.eigvalsh(ways))[::-1];return int(np.argmax(e[:8]/e[1:9]))+1,e
def parts(W,K,tries=20):
    """turn its first K ways until each, on its own, stays at one level as often as it can. Knows nothing of the real kinds (early/p8.py tried three rules)"""
    Z=W-W.mean(0);u,_,_=np.linalg.svd(Z,full_matrices=False);X=u[:,:K]*np.sqrt(len(W));r=np.random.default_rng(0);best=(1e9,None);th=np.linspace(-np.pi/4,np.pi/4,61)
    cost=lambda y:-np.exp(-((y[:,None]-np.linspace(y.min(),y.max(),40))/.15)**2).sum(0).max()
    for _ in range(tries):
        B=np.linalg.qr(r.normal(0,1,(K,K)))[0]
        for _ in range(10):
            for i,j in itertools.combinations(range(K),2):
                Y=X@B;h=th[np.argmin([cost(Y[:,i]*np.cos(a)-Y[:,j]*np.sin(a))+cost(Y[:,i]*np.sin(a)+Y[:,j]*np.cos(a)) for a in th])];Q=np.eye(K);Q[i,i]=Q[j,j]=np.cos(h);Q[j,i]=-np.sin(h);Q[i,j]=np.sin(h);B=B@Q
        c=sum(cost((X@B)[:,i]) for i in range(K))
        if c<best[0]:best=(c,B)
    return X@best[1]
def match(Y,C):
    """best pairing of parts with kinds, mean size of correlation"""
    k=C.shape[1];cc=np.abs(np.corrcoef(Y.T,C.T)[:Y.shape[1],Y.shape[1]:]);return max(np.mean([cc[p[i],i] for i in range(k)]) for p in itertools.permutations(range(Y.shape[1]),k)) if Y.shape[1]>=k else np.nan
def seen(a,b):
    """the drift, turn and split that best turn pattern a into pattern b, and how much of the change they explain"""
    c=np.zeros(5);c[4]=.97;f=lambda c:c[4]*move(a,c[:4])
    for _ in range(6):
        y=f(c);J=np.stack([(f(c+1e-4*np.eye(5)[i])-y).ravel()/1e-4 for i in range(5)],1);c=c+np.linalg.lstsq(J,(b-y).ravel(),rcond=None)[0];c[:4]=np.clip(c[:4],-1.5,1.5)
    still=b-(a*b).sum()/(a*a).sum()*a;return c[:4],1-((b-f(c))**2).sum()/(still**2).sum(),(still**2).sum()/(b**2).sum()
def dream(s,r,n=400,settle=100,every=5,shift=.03):
    """nothing comes in"""
    mean=s.mean.mean(0);O=s.ways.mean(0) if s.o['slow'] else np.eye(D)*s.o['born']
    if s.mix is not None:O=s.mix@O@s.mix.T
    if not s.o['slow']:mean=mean*0
    R=np.linalg.cholesky(O+1e-9*np.eye(D));w=s.w.mean(0);m=np.zeros((M,2));F=np.empty((M,10));tr=np.zeros((M,2,D));out=[]
    for t in range(n):
        w=mean+np.sqrt(1-shift)*(w-mean)+np.sqrt(shift)*(R@r.normal(0,1,D));a=m.copy();tr[:]=0;_ahead(m,w[None],F,tr,SIDE,LOUD)
        if t>=settle and t%every==0:c,share,size=seen(a,m);out.append((*c,share,size,np.sqrt((a**2).mean())))
        p=r.permutation(M)[:16];m=m+EVEN[:,p]@r.normal(0,.3,(16,2))
    return np.array(out)
def four(r):c=np.zeros(4);on=r.permutation(4)[:r.integers(1,3)];c[on]=r.uniform(world.LEAST,world.MOST,len(on));return c
def laws(s,d):e=np.r_[np.where(d['since']==0)[0][1:],len(d['since'])];return np.array([s.path[i-5:i].mean(0) for i in e]),np.array([d['c'][i-1] for i in e])
def f(a):
    seed,arm=a;d=world.life(seed);from run import ARMS;s=Sheet(seed=seed,**ARMS[arm]);s.live(d);k,e=standing(s.ways.mean(0));W,C=laws(s,d);o=dict(seed=seed,arm=arm,ways=k,**{f'way{i+1}':e[i] for i in range(6)},match=match(parts(W,3),C[:,:3]))
    q=np.random.default_rng([seed,1]);Y=parts(W,3);o['match_any_turn']=np.mean([match(Y@np.linalg.qr(q.normal(0,1,(3,3)))[0],C[:,:3]) for _ in range(20)])
    x=dream(s,np.random.default_rng([seed,2]));o.update(share=np.average(x[:,4],weights=x[:,5]),loud=x[:,6].mean(),three_at_once=np.mean((np.abs(x[:,:3])>.15).all(1)),**{'dream_'+n:np.abs(x[:,i]).mean() for i,n in enumerate(KINDS)})
    if arm=='sheet':
        r=np.random.default_rng([seed,3]);T=lambda s_,k:np.mean([s_.copy().live(world.test(seed,k,i,d['v'][-1]))[4:15].mean() for i in range(4)])
        for k in('new','three'):o['before_'+k]=T(s,k)
        g=s.copy();h=world.unfold(d['v'][-1],r,[(four(r),int(r.integers(30,71))) for _ in range(30)],16);g.live(h);k_,e=standing(g.ways.mean(0));o.update(later_ways=k_,**{f'later_way{i+1}':e[i] for i in range(6)})
        g.m[:]=s.m;g.P[:]=s.P;g.tr[:]=s.tr                                                            # tested on the same stretches as before, with the same picture
        for k in('new','three'):o['later_'+k]=T(g,k)
    return o
if __name__=='__main__':
    with Pool(4) as p:D_=pd.DataFrame(p.map(f,[(s,a) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for a in('sheet','quick','shuffled')],chunksize=1))
    D_.to_csv(sys.argv[1],index=False,float_format='%.5g')
