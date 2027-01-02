"""python run.py out.csv first last"""
import sys,time,numpy as np,pandas as pd
from multiprocessing import Pool
from senses import *
from relate import *
STEPS=14;EACH=10
def live(sense,seed,rel,r,n=40):
    """a life of the level above in one sense: 40 stretches, in about 7 of 10 the changes follow a relation"""
    s,g,v=ordinary(sense,seed);h=Above().h.copy()
    for i in range(n):
        d=sense.unfold(r,sequence(r,rel() if r.random()<.7 else None,sense.d,STEPS),v);v=d['v'][-1];a=Above(h);go(s,g,d,STEPS,a);h=a.sink(h,1/(i+2))
    return .97*h+.03*Above().h
def f(j):
    seed,way=j;A,B=(Wind,Sound) if way=='wind to sound' else (Sound,Wind);r=np.random.default_rng([seed,333]);P0=r.uniform(7,16);rho=r.uniform(.94,1);P1=P0*(1.8 if P0<11 else .55);r=np.random.default_rng([seed,334,int(A is Wind)]);out=[]
    REL=lambda:relation(r,P0*np.exp(r.normal(0,.04)),rho);OTH=lambda:relation(r,P1*np.exp(r.normal(0,.04)),rho)
    H={'no past':Above().h,'other sense':live(A,seed,REL,r),'this sense':live(B,seed,REL,r),'other sense, another relation':live(A,seed,OTH,r),'other sense, no relations':live(A,seed,lambda:None,r)};z=H['other sense'];p=r.permutation(K);H['shuffled']=np.r_[z[:K][p],z[K]]
    s0,g,v=ordinary(B,seed)
    for test,rel in(('same',REL),('another',OTH),('none',lambda:None)):
        for i in range(EACH):
            d=B.unfold(r,sequence(r,rel(),B.d,STEPS),v);R={k:go(s0.copy(),g,d,STEPS,None if k=='alone' else Above(H[k])) for k in['alone']+list(H)}
            for k,x in R.items():
                for guided in((0,) if k=='alone' else(0,1)):
                    e=wrong(trust(d,[R['alone'],x]) if guided else x[0],d).reshape(STEPS,HOLD).mean(1);out.append(dict(seed=seed,way=way,test=test,number=i,arm=k+(' + trust' if guided else ''),early=e[2:7].mean(),late=e[7:].mean(),sure4=x[2][3] if k!='alone' else np.nan,sure14=x[2][-1] if k!='alone' else np.nan))
    return out
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:pd.DataFrame(sum(p.map(f,[(s,w) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for w in('wind to sound','sound to wind')],chunksize=1),[])).to_csv(sys.argv[1],index=False,float_format='%.5g')
    print('seconds',round(time.time()-t))
