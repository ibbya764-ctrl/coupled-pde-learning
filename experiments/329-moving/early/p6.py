"""Pilot 6, seeds 1601-1608. Every place its own law (evidence evens out with neighbours), against one law for the whole sheet. python p6.py touches"""
import sys;sys.path.insert(0,'..')
import numpy as np,time
from multiprocessing import Pool
import world
from medium import Sheet,told
WIN=((0,4),(4,8),(8,15),(15,30),(30,45));T=int(sys.argv[1]) if len(sys.argv)>1 else 16
S={f'{w} {n}':dict(a,whole=w=='whole') for w in('whole','places') for n,a in {'quick':dict(arm='quick',born=.05,shift=.06,pull=True),'sheet':dict(shift=.1,floor=1e-3)}.items()}
def f(a):
    seed,n=a;d=world.life(seed,T);o={}
    s=Sheet(seed=seed,**S[n]);e=s.live(d);o['life']=e.mean();o['loud']=abs(s.m).max();o['differ']=s.w.std(0).max();o['eig']=np.sort(np.linalg.eigvalsh(s.ways.mean(0)))[::-1][:5]
    for k in world.TESTS:o[k]=np.mean([[x[i:j].mean() for i,j in WIN] for x in(s.copy().live(world.test(seed,k,i_,d['v'][-1],T)) for i_ in range(2))],0)
    return n,o
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:R=p.map(f,[(s,n) for n in S for s in range(1601,1605)],chunksize=1)
    print(f'{T} touches. Moments 5-8, 9-15, 16-30, 31-45 | ',list(world.TESTS))
    for n in S:
        q=[o for a,o in R if a==n];print(n.ljust(16),' | '.join(' '.join(f'{x:.3f}'[1:] for x in np.mean([o[k] for o in q],0)[1:]) for k in world.TESTS),' life',round(np.mean([o['life'] for o in q]),3),'loudest',round(max(o['loud'] for o in q),1),'laws differ by',round(np.mean([o['differ'] for o in q]),4),'ways',np.round(np.mean([o['eig'] for o in q],0),3))
    print(round(time.time()-t),'s')
