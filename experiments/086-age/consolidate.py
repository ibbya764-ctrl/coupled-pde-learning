from growing import *
class Compact:
    def __init__(self,mode):
        self.mode=mode
        self.M=np.empty((0,16,16),dtype='B')
        self.N=np.empty_like(self.M)
        self.Q=np.empty_like(self.M) if mode=='outcome' else None
    def size(self):
        return self.M.nbytes+self.N.nbytes+(self.Q.nbytes if self.Q is not None else 0)
    def predict(self,f,d):
        x,y,t=starts(f,4)
        if len(self.M):
            M=self.M*(.48/255)
            ready=self.N>0
            cand=np.concatenate([np.where(ready,M,d),d[None]])
            loss=heat(((advance(x[None],y[None],cand[:,None,None],4)-t)**2).mean((1,2)),4)
            idx=np.argmin(np.where(ready,loss[:-1],np.inf),axis=0)
            j,k=np.indices(d.shape)
            best=loss[idx,j,k];fresh=loss[-1]+1e-9
            accept=best<1.7*fresh
            gain=np.clip((best-fresh)/(best+fresh),0,1)
            n=self.N[idx,j,k].astype(float)
            w=n/(1+n)*(1-gain)*accept
            if self.mode=='outcome':
                w*=np.minimum(1,self.Q[idx,j,k]/128)
            pred=d+w*(M[idx,j,k]-d)
            # consolidate even if replay fails, but do not force reuse now
            distance=np.where(ready,abs(M-d),np.inf)
            near=distance.argmin(0)
            same=distance.min(0)<.024
            take=accept|same
            index=np.where(accept,idx,near)
        else:
            pred=d.copy();take=np.zeros_like(d,bool);index=np.zeros_like(d,int)
        vacant=self.N==0
        if np.any(~take&~vacant.any(0)) and (self.mode!='sixcompact' or len(self.N)<6):
            self.M=np.concatenate([self.M,np.zeros((1,16,16),dtype='B')])
            self.N=np.concatenate([self.N,np.zeros((1,16,16),dtype='B')])
            if self.Q is not None:self.Q=np.concatenate([self.Q,np.full((1,16,16),128,dtype='B')])
        vacant=self.N==0
        valid=take|vacant.any(0)
        j,k=np.indices(d.shape)
        key=(np.where(take,index,vacant.argmax(0)),j,k)
        n=self.N[key].astype(float)
        value=(n*self.M[key]+d*255/.48)/(n+1)
        self.M[key]=np.where(valid,np.rint(value),self.M[key]).astype('B')
        self.N[key]=np.where(valid,np.minimum(n+1,255),n).astype('B')
        if self.Q is not None:self.key=key;self.valid=valid
        return pred
    def feedback(self,fresh,pred,observation):
        # invoked only AFTER forecast. observable final height is noisy
        a,b=heat(np.stack([(fresh-observation)**2,(pred-observation)**2])[:,0],4)
        delta=(a-b)/(a+b+1e-10)
        q=self.Q[self.key].astype(float)
        self.Q[self.key]=np.where(self.valid,np.clip(np.rint(.82*q+.18*(128+127*delta)),0,255),q).astype('B')
def compare(seed):
    rows=[];rng=np.random.default_rng(seed+520500)
    for kind,ep,k,f,t in streams(seed,offset=455000,extra=True):
        if ep==0:
            old=Trace(4);grow=Growing('growing')
            models={m:Compact(m) for m in ['consolidate','sixcompact','outcome']}
            fixed=Growing('fixed')
        d=reinforce(f);base=roll(f,d)
        options={'none':(base,0,0),'six':(roll(f,old.recall(f,d)[0]),24576,6)}
        for name,bank in [('growing',grow),('fixed',fixed)]:
            pred=roll(f,bank.step(f,d));options[name]=pred,bank.payload(),len(bank.maps)
        for name,bank in models.items():
            pred=roll(f,bank.predict(f,d));options[name]=pred,bank.size(),len(bank.M)
        for name,(pred,size,num) in options.items():
            rows.append([seed,kind,ep,k,name,rel(pred,t),size,num])
        models['outcome'].feedback(base,options['outcome'][0],t+rng.normal(0,.035,t.shape))
    return rows
if __name__=='__main__':
 with Pool(8) as pool:rows=sum(pool.map(compare,range(24)),[])
 with open('confirm_age.csv','w') as f:
    w=csv.writer(f);w.writerow('seed world episode kind model error bytes cells'.split());w.writerows(rows)
