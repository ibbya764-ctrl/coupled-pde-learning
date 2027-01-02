"""Pilot 3, seeds 1653-: the whole way. Life in one sense, test in the other. python p3.py first last from-to"""
import sys;sys.path.insert(0,'..')
import numpy as np
from multiprocessing import Pool
from senses_1 import *
from relate import *
STEPS=14
def live(sense,seed,rel,r,n=40):
    s,g,v=ordinary(sense,seed);a=Above();h=a.h.copy()
    for i in range(n):
        d=sense.unfold(r,sequence(r,rel() if r.random()<.7 else None,sense.d,STEPS),v);v=d['v'][-1];a=Above(h);go(s,g,d,STEPS,a);h=a.sink(h,1/(i+2))
    return .97*h+.03*Above().h
def f(j):
    seed,way=j;A,B=(Wind,Sound) if way=='wind-sound' else (Sound,Wind);r=np.random.default_rng([seed,333,len(way)*0+(A is Wind)]);P0=r.uniform(7,16);rho=r.uniform(.94,1);P1=P0*(1.8 if P0<11 else .55);o={}
    REL=lambda:relation(r,P0*np.exp(r.normal(0,.04)),rho);OTH=lambda:relation(r,P1*np.exp(r.normal(0,.04)),rho)
    H={'no past':Above().h,'lived it in the other sense':live(A,seed,REL,r),'lived it in this sense':live(B,seed,REL,r),'lived another relation':live(A,seed,OTH,r)};z=H['lived it in the other sense'];p=r.permutation(K);H['shuffled']=np.r_[z[:K][p],z[K]];H['told the steps only']=np.r_[np.full(K,1e-12),1.]
    s0,g,v=ordinary(B,seed)
    for test,rel in(('same',REL),('none',lambda:None)):
        for i in range(12):
            x=sequence(r,rel(),B.d,STEPS);d=B.unfold(r,x,v)
            for k in['alone']+list(H):
                a=None if k=='alone' else Above(H[k]);e,_=go(s0.copy(),g,d,STEPS,a);o.setdefault((test,k),[]).append(np.r_[e[2:7].mean(),e[7:].mean(),0 if a is None else a.belief()[:K].sum()])
    return way,{k:np.mean(v,0) for k,v in o.items()}
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2])
    with Pool(4) as p:R=p.map(f,[(s,w) for w in('wind-sound','sound-wind') for s in range(a,b+1)],chunksize=1)
    for w in('wind-sound','sound-wind'):
        print('\n'+w+': error in steps 3-7, steps 8-14, how sure of a relation at the end.  same | none')
        Q=[x for v,x in R if v==w]
        for k in dict.fromkeys(k for _,k in Q[0]):print('  ',k.ljust(30),' | '.join('%.3f %.3f  %.2f'%tuple(np.mean([x[t,k] for x in Q],0)) for t in('same','none')))
