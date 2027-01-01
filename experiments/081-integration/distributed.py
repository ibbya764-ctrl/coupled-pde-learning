from confirm import *
class Trace:
    def __init__(self,steps):
        self.steps=steps
        self.M=np.zeros((6,16,16))
        self.C=np.zeros_like(self.M)
    def recall(self,f,d):
        x,y,t=starts(f,4)
        dstack=np.concatenate([self.M,d[None]])
        mismatch=(advance(x[None],y[None],dstack[:,None,None],4)-t)**2
        losses=heat(mismatch.mean((1,2)),self.steps)
        local=losses[-1]
        ready=self.C>0
        idx=np.argmin(np.where(ready,losses[:-1],np.inf),axis=0)
        k=np.arange(len(self.M))[:,None,None]
        select=(k==idx)&ready
        best=(losses[:-1]*select).sum(0)
        accept=(best<1.7*local+1e-8)&select.any(0)
        newslot=(k==np.argmax(~ready,axis=0))&~ready
        write=np.where(accept,select,newslot)
        self.C+=write
        self.M+=write*(d-self.M)/np.maximum(self.C,1)
        w=(select*self.M).sum(0)
        gain=np.clip((best-local)/(best+local+1e-8),0,1)
        return np.where(accept,w+gain*(d-w),d),accept.mean()
def evaluate(seed):
    rows=[]
    for kind in ['analytic','matched','flux']:
        rng=np.random.default_rng(177000+seed)
        seq=sum([list(rng.permutation(4)) for _ in range(4)],[])
        memories={k:Trace(k) for k in [0,4,32]}
        archive=Archive()
        for ep,k in enumerate(seq):
            F=alternate(rng,k,22,kind)
            f=F[:,:10]+rng.normal(0,.035,F[:,:10].shape)
            d=reinforce(f)
            options={'none':(d,0),'central':archive.use(f,d)}
            for step,mem in memories.items():options[str(step)]=mem.recall(f,d)
            for name,(m,reuse) in options.items():
                rows.append([seed,kind,ep,k,name,rel(roll(f,m),F[:,-1]),reuse])
    return rows
if __name__=='__main__':
 with Pool(8) as pool:rows=sum(pool.map(evaluate,range(24)),[])
 with open('distributed.csv','w') as f:
    wr=csv.writer(f);wr.writerow('seed world episode kind model error reused'.split());wr.writerows(rows)
 for model in ['none','central','0','4','32']:
    print(model,[float(round(100*np.mean([r[5] for r in rows if r[4]==model and r[2]>=4 and r[1]==world]),3)) for world in ['matched','flux','analytic']])
