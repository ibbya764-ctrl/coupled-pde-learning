from common import *
def blur(x):
    return .4*x+.15*sum(np.roll(x,s,j) for s in [1,-1] for j in [-2,-1])
class Field:
    def __init__(self,mode):
        self.mode=mode
        self.w=np.zeros((16,16,12))
        self.m=self.w.copy()
        self.D=np.zeros((2,16,16))
        self.conf=np.zeros((16,16))
    def step(self,X,Y):
        # Both observed transitions are available before the 12-step prediction.
        w,m=self.w,self.m
        ef=Y-(X*w).sum(-1);em=Y-(X*m).sum(-1)
        f=blur((ef**2).mean(0));s=blur((em**2).mean(0))
        trust=self.conf*np.maximum(0,(f-s)/(f+s+.0005))
        if self.mode=='forget':trust*=0
        # Recall for the immediate forecast and the next update
        out=w+trust[...,None]*(m-w)
        e=Y-(X*out).sum(-1)
        w=out+.75*(X*e[...,None]).sum(0)/(.001+(X*X).sum((0,3)))[...,None]
        # Symmetric edge conductance follows the error from borrowing a neighbour's rule.
        flux=0
        for j in range(2):
            diff=np.roll(w,-1,j)-w
            cost=((X*diff).sum(-1)**2+(np.roll(X,-1,j+1)*diff).sum(-1)**2).mean(0)*.5
            self.D[j]=.9*self.D[j]+.1*cost
            g=1/(1+(self.D[j]/.004)**2)
            if self.mode=='uniform':g=np.ones_like(g)
            if self.mode=='isolated':g=np.zeros_like(g)
            flow=g[...,None]*diff
            flux+=flow-np.roll(flow,1,j)
        self.w=w+.075*flux
        # New reliable states consolidate. A large discrepancy protects a settled trace.
        self.conf+=.03*((f<.007)-self.conf)
        stable=np.maximum(0,1-s/.04)
        rate=.065*(1-self.conf+self.conf*stable)
        if self.mode!='leaky':rate*=1/(1+((np.sum((self.w-m)**2,-1)/.03)**2)*self.lock)
        self.m=m+rate[...,None]*(self.w-m)
        self.lock+=.03*(1-self.lock)*((s<.004)&(self.conf>.75))
        self.last=trust
        return out
    lock=0.
def data(r,c,n,ks=[1,2,3,4]):
    U,V,_=movie(r,n,c,ks,[-dt,0,dt,13*dt])
    a,b=[u[:3]+r.normal(0,.003,u[:3].shape) for u in [U,V]]
    X=np.stack([inputs(a[1],b[1]),inputs(b[1],a[1])],1)
    Y=np.stack([(a[2]-a[0])/(2*dt),(b[2]-b[0])/(2*dt)],1)
    return X,Y,a,b,U[-1],V[-1]
def forecast(a,b,W):
    p,q=a[1],b[1];u,v=a[2],b[2]
    for _ in range(12):
        p,q,u,v=u,v,p+2*dt*predict_rate(u,v,W),q+2*dt*predict_rate(v,u,W)
    return u,v
def run(seed):
    r=np.random.default_rng(12050000+seed)
    j=(np.arange(16)+r.integers(16))%16
    A=np.where(j<8,.65,1.35);B=2-A
    rows=[];models={k:Field(k) for k in ['forget','isolated','uniform','leaky','full']}
    for block,(c,n) in enumerate([(A,280),(B,80),(A,80),(B,80)]):
        X,Y,a,b,U,V=data(r,c,n)
        for k,m in models.items():
            W=[];recall=[]
            for i in range(n):
                W.append(m.step(X[i],Y[i]))
                recall.append(m.last.mean())
            u,v=forecast(a,b,np.stack(W))
            z=np.sqrt(((u-U)**2+(v-V)**2).sum((1,2))/(U**2+V**2).sum((1,2)))
            for i in range(n):
                rows.append([seed,k,block,i,z[i],recall[i]])
            if seed==0 and k=='full':np.savez('block%d.npz'%block,w=m.w,m=m.m,D=m.D,conf=m.conf,c=c)
    return rows
def save(fn,path,header,seeds):
    with Pool(4) as pool:res=pool.map(fn,seeds)
    with open(path+'.csv','w') as f:
        w=csv.writer(f);w.writerow(header.split())
        for a in res:w.writerows(a)
if __name__=='__main__':save(run,'stream','seed method block i error recall',range(32))
