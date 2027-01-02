"""Small check before anything is built, seeds 1653-. Only the level above, on made-up changes. Life in a sense with 3 numbers, test in one with 2. python p1.py"""
import sys;sys.path.insert(0,'..')
import numpy as np
from multiprocessing import Pool
from relate_1 import *
def f(seed):
    r=np.random.default_rng([seed,333]);o={};P0=r.uniform(7,16);rho=r.uniform(.94,1);REL=lambda:relation(r,P0*np.exp(r.normal(0,.04)),rho);other=(lambda p:relation(r,p,1.) )(P0*(1.8 if P0<11 else .55))
    def live(d,rel,n=40):
        s=Above();h=s.h.copy()
        for i in range(n):
            s.h=h;s.begin()
            for y in sequence(r,rel() if r.random()<.7 else None,d,14):s.step(y+r.normal(0,.12,d),.12)
            h=s.sink(h,1/(i+2))
        return .97*h+.03*Above().h
    H={'no past':None,'lived in the other sense':live(3,REL),'lived in this sense':live(2,REL)};z=H['lived in the other sense'];p=r.permutation(K);H['the same, shuffled']=np.r_[z[:K][p],z[K]]
    for test,rel in(('same relation',REL),('another relation',lambda:other),('no relation',lambda:None)):
        for i in range(30):
            x=sequence(r,rel(),2,12);y=x+r.normal(0,.12,x.shape);S={k:Above(h) for k,h in H.items()}
            for t in range(11):
                for k,s in S.items():
                    s.step(y[t],.12)
                    if t in(2,4,6,8):o.setdefault((test,k,t+1),[]).append(((s.ahead(1)-x[t+1])**2).sum());o.setdefault((test,k+' *',t+1),[]).append(1-s.belief()[K])
                if t in(2,4,6,8):o.setdefault((test,'stays as it is',t+1),[]).append(((y[t]-x[t+1])**2).sum());o.setdefault((test,'nothing',t+1),[]).append((x[t+1]**2).sum())
    return {k:np.mean(v) for k,v in o.items()}
if __name__=='__main__':
    with Pool(4) as p:R=p.map(f,range(1653,1665))
    for t in('same relation','another relation','no relation'):
        print('\n'+t+': error of the next change, after seeing 3, 5, 7, 9 (1 is expecting nothing) | how sure that there is a relation');q=lambda k,n:np.mean([x[t,k,n] for x in R])
        for k in dict.fromkeys(k for a,k,_ in R[0] if '*' not in k and k!='nothing'):print('  ',k.ljust(28),' '.join(f'{np.sqrt(q(k,n)/q("nothing",n)):.2f}' for n in(3,5,7,9)),'|',' '.join(f'{q(k+" *",n):.2f}' for n in(3,5,7,9)) if k!='stays as it is' else '')
