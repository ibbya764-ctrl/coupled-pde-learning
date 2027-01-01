from distributed import *
from memory import Age,trust
def tests(seed):
    rows=[]
    for kind in ['matched','flux','analytic','return','drift']:
        rng=np.random.default_rng(193000+seed)
        if kind in ['matched','flux','analytic']:
            seq=sum([list(rng.permutation(4)) for i in range(4)],[])
        elif kind=='return':seq=[0]*6+[1,2,3]*10+[0]*4
        else:seq=list(range(40))
        banks={name:Age(name) for name in ['recent','all','density','flat','mean']}
        prior=Trace(4)
        for ep,k in enumerate(seq):
            if kind=='drift':
                height=.24+.125*np.sin(ep*.16)
                u,v=waves(int(rng.integers(2**30)),.15,1,1,(1,4),2)[0][0]
                frames=[u,v]
                for j in range(20):
                    u,v=v,2*v-u+height*lap(v);frames.append(v)
                F=np.stack(frames)[None]
            else:F=alternate(rng,k,22,'matched' if kind=='return' else kind)
            f=F[:,:10]+rng.normal(0,.035,F[:,:10].shape)
            d=reinforce(f)
            fixed=prior.recall(f,d)[0]
            models={'none':(d,0,0),'six':(fixed,prior.M.nbytes+prior.C.nbytes,6)}
            for name,bank in banks.items():
                m=bank.query(d,0 if name=='flat' else .5)
                if name=='density':
                    gated=trust(f,d,m)
                    fast=bank.query(d,1.5)
                bank.store(d)
                models[name]=(m,bank.payload(),len(bank.cells))
            models['gated']=(gated,*models['density'][1:])
            models['fast']=(fast,*models['density'][1:])
            for name,(m,size,n) in models.items():
                rows.append([seed,kind,ep,k,name,rel(roll(f,m),F[:,-1]),size,n])
    return rows
if __name__=='__main__':
 with Pool(8) as pool:rows=sum(pool.map(tests,range(24)),[])
 with open('bench.csv','w') as f:
    w=csv.writer(f);w.writerow('seed world episode kind model error bytes cells'.split());w.writerows(rows)
