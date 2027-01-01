from stream import *
def score(X,Y,W):
    return ((Y-(X*W[...,None,:,:,:]).sum(-1))**2).mean((-3,-1))
def select(X,Y,bank,mode):
    e=score(X,Y,bank)
    if mode=='global': e=np.broadcast_to(e.mean(-1,keepdims=True),e.shape)
    if mode=='pixel':return np.take_along_axis(bank,((Y-(X*bank[:,None]).sum(-1))**2).mean(1).argmin(0)[None,...,None],axis=0)[0]
    return bank[e.argmin(0),np.arange(16)]
class Expand:
    def __init__(self):
        self.bank=[];self.fast=Field('forget');self.good=0;self.n=0
    def step(self,X,Y):
        b=self.weights if self.bank else []
        if len(b):
            e=score(X,Y,b).mean(1)
            if e.min()<.04:
                f=self.bank[e.argmin()]
                self.fast=Field('forget');self.good=0
                return f.step(X,Y)
        w=self.fast.step(X,Y)
        self.good=self.good+1 if score(X,Y,w).mean()<.025 else 0
        if self.good>=5:
            self.bank.append(self.fast); self.fast=Field('forget');self.good=0
        return w
    @property
    def weights(self):return np.stack([f.w for f in self.bank])
def loss(a,b,W,U,V):
    u,v=forecast(a,b,np.stack(W))
    return np.sqrt(((u-U)**2+(v-V)**2).sum((1,2))/(U**2+V**2).sum((1,2)))
def run(seed):
    r=np.random.default_rng(170000+seed)
    j=(np.arange(16)+r.integers(16))%16
    A=np.where(j<8,.65,1.35);B=2-A
    m=Expand(); single=Field('full');rows=[]
    for h,(c,n) in enumerate([(A,280),(B,80),(A,80),(B,80)]):
        X,Y,a,b,U,V=data(r,c,n)
        for name,obj in [('single',single),('expand',m)]:
            W=[];count=[]
            for x,y in zip(X,Y):
                W.append(obj.step(x,y));count.append(len(m.bank) if name=='expand' else 1)
            for i,z in enumerate(loss(a,b,W,U,V)):rows.append([seed,name,h,i,z,count[i]])
    bank=m.weights
    if seed==1:np.savez('learned.npz',bank=bank,A=A,B=B)
    # Compress by clustering all 12-component stencils. No speed labels.
    flat=bank.reshape(-1,12)
    _,_,vh=np.linalg.svd(flat-flat.mean(0),full_matrices=False)
    proj=flat@vh[0]
    centers=flat[[proj.argmin(),proj.argmax()]]
    for _ in range(10):
        idx=((flat[:,None]-centers)**2).sum(-1).argmin(1)
        centers=np.stack([flat[idx==k].mean(0) for k in range(2)])
    compact=centers[idx].reshape(bank.shape)
    for h,c in enumerate([A,B,np.where(j%2,.65,1.35),r.permutation(A),np.ones(16),r.uniform(.65,1.35,16),r.choice([.45,1.55],16)],4):
        X,Y,a,b,U,V=data(r,c,32)
        for name in ['global','pixel','row','compact','blend','constant','compactBlend']:
            W=[]
            for x,y in zip(X,Y):
                if name=='constant':w=bank.mean(0)
                elif name in ['blend','compactBlend'] and len(bank)==2:
                    basis=compact if name=='compactBlend' else bank
                    d=(x*(basis[1]-basis[0])).sum(-1)
                    residual=y-(x*basis[0]).sum(-1)
                    t=np.clip((d*residual).sum((0,2))/((d*d).sum((0,2))+1e-8),0,1)
                    w=basis[0]+t[:,None,None]*(basis[1]-basis[0])
                else:w=select(x,y,compact if name=='compact' else bank,name)
                W.append(w)
            for i,z in enumerate(loss(a,b,W,U,V)):rows.append([seed,name,h,i,z,len(bank)])
    return rows
if __name__=='__main__':save(run,'results','seed method block i error count',range(1,25))
