from distributed import *
# Each learned map is a sample along a growing memory axis, spatially local retrieval.
class Growing:
    def __init__(self,mode):
        self.mode=mode;self.clock=0
        self.maps=np.empty((0,16,16),np.uint8)
        self.count=np.empty_like(self.maps)
        self.age=np.empty((0,16,16),np.int32) if mode in ('age','feedback','hybrid','shift') else None
        self.credit=np.empty_like(self.maps) if mode in ('feedback','hybrid','shift') else None
    def payload(self):
        return sum(v.nbytes for v in [self.maps,self.count,self.age,self.credit] if v is not None)+8
    def step(self,f,d,propagate=advance):
        self.clock+=1
        if len(self.maps)==0:
            self.maps=np.rint(d[None]*255/.48).astype('B')
            self.count=np.ones_like(self.maps)
            if self.age is not None:self.age=np.ones_like(self.maps,dtype=np.int32)
            if self.credit is not None:self.credit=np.full_like(self.maps,128)
            return d
        x,y,t=starts(f,4)
        M=self.maps*(.48/255)
        # Empty locations initialise predicted propagation with current estimate.
        ready=self.count>0
        fields=np.concatenate([np.where(ready,M,d),d[None]])
        loss=heat(((propagate(x[None],y[None],fields[:,None,None],4)-t)**2).mean((1,2)),4)
        trial=loss[-1]+1e-9;cost=loss[:-1]
        idx=np.argmin(np.where(ready,cost,np.inf),axis=0)
        selected=idx[None]==np.arange(len(M))[:,None,None]
        best=(cost*selected).sum(0)
        accept=(best<1.7*trial)
        if self.mode in ['hybrid','shift']:
            # Avoid allocating an entire layer for isolated outliers
            accept|=heat((~accept).astype(float),2)<.25
        # count per position can grow, except for fixed control
        need=~accept&ready.all(0)
        add=need.any() and (self.mode!='fixed' or len(M)<6)
        if add:
            self.maps=np.concatenate([self.maps,np.zeros_like(self.maps[:1])])
            self.count=np.concatenate([self.count,np.zeros_like(self.count[:1])])
            if self.age is not None:self.age=np.concatenate([self.age,np.zeros_like(self.age[:1])])
            if self.credit is not None:self.credit=np.concatenate([self.credit,np.full_like(self.credit[:1],128)])
        available=self.count==0
        write_idx=np.where(accept,idx,np.argmax(available,0))
        j,k=np.indices(idx.shape);ix=(write_idx,j,k)
        old=(M*selected).sum(0)
        count=self.count[ix].astype(float)
        w=count.copy()
        if self.age is not None:
            lag=self.clock-self.age[ix]
            w/=np.sqrt(np.maximum(1,lag))
            self.age[ix]=self.clock
        if self.credit is not None:
            credit=self.credit[ix]/255
            # Test how useful cached values have been before refreshing.
            w*=np.clip(2*credit,.15,1.85)
            new=np.clip((trial-best)/(trial+best),-1,1)*.5+.5
            self.credit[ix]=np.where(accept,np.rint(255*(.75*credit+.25*new)),128).astype('B')
        gain=np.clip((best-trial)/(best+trial),0,1)
        out=np.where(accept,d+(1-gain)*(old-d)*w/(w+1),d)
        updated=np.where(accept,old+(d-old)/(1+count),d)
        valid=accept|available.any(0)
        self.maps[ix]=np.where(valid,np.rint(updated*255/.48),self.maps[ix]).astype('B')
        self.count[ix]=np.where(valid,np.minimum(count+1,255),count).astype('B')
        return out

def streams(seed,offset=193000,extra=False):
    for kind in ['matched','flux','analytic','return','drift']+(['long'] if extra else []):
        rng=np.random.default_rng(offset+seed)
        if kind in ['matched','flux','analytic']:
            seq=sum([list(rng.permutation(4)) for i in range(4)],[])
        elif kind=='return':seq=[0]*6+[1,2,3]*10+[0]*4
        elif kind=='long':seq=sum([list(rng.permutation(12)) for i in range(8)],[])
        else:seq=list(range(40))
        for ep,k in enumerate(seq):
            if kind in ['drift','long']:
                h=.24+.125*np.sin(ep*.16) if kind=='drift' else .065+.032*k
                u,v=waves(int(rng.integers(2**30)),.15,1,1,(1,4),2)[0][0]
                frames=[u,v]
                for j in range(20):
                    u,v=v,2*v-u+h*lap(v);frames.append(v)
                F=np.stack(frames)[None]
            else:F=alternate(rng,k,22,'matched' if kind=='return' else kind)
            f=F[:,:10]+rng.normal(0,.035,F[:,:10].shape)
            yield kind,ep,k,f,F[:,-1]
def testgrow(seed):
    rows=[]
    for kind,ep,k,f,t in streams(seed,extra=True):
        if ep==0:
            prior=Trace(4)
            banks={name:Growing(name) for name in ['fixed','growing','age','feedback','hybrid']}
        d=reinforce(f)
        for label,m,size,n in [('none',d,0,0),('six',prior.recall(f,d)[0],prior.M.nbytes+prior.C.nbytes,6)]:
            rows.append([seed,kind,ep,k,label,rel(roll(f,m),t),size,n])
        for label,bank in banks.items():
            m=bank.step(f,d)
            rows.append([seed,kind,ep,k,label,rel(roll(f,m),t),bank.payload(),len(bank.maps)])
    return rows
if __name__=='__main__':
 with Pool(8) as pool:rows=sum(pool.map(testgrow,range(24)),[])
 with open('growing.csv','w') as f:
    w=csv.writer(f);w.writerow('seed world episode kind model error bytes cells'.split());w.writerows(rows)
