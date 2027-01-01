"""Pilot only. In season 2, with A's law held still: by how much does a recent law beat it, problem by problem? Varies how long the recent law remembers, how hard it leans, and how widely copies even out."""
import sys;sys.path.insert(0,'.')
import method;from method import *
from multiprocessing import Pool
def f(a):
    seed,keep,lean,wide=a;method.LEAN=lean;method.even=lambda t,k=6:even(t,wide);kinds=4;n=40;P=[np.zeros(LN),np.zeros(LN)];Q=[np.ones(LN),np.ones(LN)];lay={(c,j):layout(seed,c,j) for c in 'AB' for j in range(4)};S=Law(1.);R=Law(keep);d=[]
    for k in range(80):
        name='AB'[k//n];y,at,z=problem((lay[name,(k%n)*kinds//n],np.ones(M),np.random.default_rng([seed,k,7])));v=np.full(M,np.nan);v[at[:128]]=z[:128];m=~np.isnan(v[A]+v[B]);v=np.nan_to_num(v);x=features(*[np.clip(P[i]/np.maximum(Q[i],.05),-1,1) for i in(0,1)]);t=np.clip(v[A]*v[B],-3,3)
        d.append(((S.says(x)-t)**2)[m].mean()-((R.says(x)-t)**2)[m].mean())
        if k<n:S.learn(x,t,m)
        R.learn(x,t,m,S)
        for i,q in enumerate((.3,.06)):P[i]+=q*m*(v[A]*v[B]-P[i]);Q[i]+=q*m*((v[A]**2+v[B]**2)/2-NOISE**2-Q[i])
    return d
if __name__=='__main__':
    C=[(kp,l,w) for w in(6,40) for kp in(.9,.95) for l in(0,3,10)]
    with Pool(4) as p:r=np.array(p.map(f,[(s,*c) for c in C for s in range(1601,1609)],chunksize=2)).reshape(len(C),8,80)
    print('old law error minus recent law error. season 1 (late) | season 2: problems 1-5, 6-10, 11-20, 21-40 | sd of one problem in season 2')
    for c,x in zip(C,r):print('wide',c[2],'keep',c[0],'lean',c[1],np.round([x[:,20:40].mean(),x[:,40:45].mean(),x[:,45:50].mean(),x[:,50:60].mean(),x[:,60:].mean(),x[:,50:].std()],3))
