from physical import *
from connection import path,apply,rel
from normalized import scaled
class Links:
    # The dimensions index action channel, receiver, source, output and input.
    def __init__(self,n=256):
        self.W=np.zeros((2,n,n,2,2))
        self.L=np.zeros((2,n,n))
        self.n=0
    def update(self,x,y):
        self.n+=1
        a,b=x.T
        u,v=y.transpose(2,0,1)
        w=self.W
        e=u[:,:,None]-w[...,0,0]*a-w[...,0,1]*b
        f=v[:,:,None]-w[...,1,0]*a-w[...,1,1]*b
        self.L-=3*(e*e+f*f)/.02205
        rate=min(.85,4/self.n)/(a*a+b*b+.001)
        w[...,0,0]+=e*(rate*a)
        w[...,0,1]+=e*(rate*b)
        w[...,1,0]+=f*(rate*a)
        w[...,1,1]+=f*(rate*b)
    def probabilities(self):
        p=np.exp(self.L-self.L.max(2,keepdims=True))
        return p/p.sum(2,keepdims=True)
    def rule(self,mode):
        p=self.probabilities()
        if mode=='hard':p=np.eye(len(p[0]))[p.argmax(2)]
        if mode=='uniform':p=np.full_like(p,1/p.shape[2])
        return (self.W*p[...,None,None]).transpose(0,1,3,2,4).reshape(2,512,512)
def setup(seed):
    r=np.random.default_rng(1830000+seed)
    data=np.load('data%d.npz'%seed)
    perm=r.permutation(256);inv=np.argsort(perm)
    T=np.stack([inv[np.roll(np.arange(256).reshape(16,16),1,j).ravel()[perm]] for j in [0,1]])
    x=data['N'].reshape(25,256,2)[:,perm]
    y=data['Y'].reshape(24,2,256,2)[:,:,perm]
    return data,x,y,T,perm,inv
def run(seed):
    data,x,y,T,perm,inv=setup(seed)
    m=np.load('model%d.npz'%seed)
    r=np.random.default_rng(1840000+seed)
    net=Links();history=[];rows=[]
    for k in range(24):
        net.update(x[k],y[k])
        if k+1 in [1,2,3,4,5,6,8,12,16,24]:
            p=net.probabilities();idx=p.argmax(-1)
            history.append([seed,k+1,(idx==T).mean(),np.take_along_axis(p,T[...,None],2).mean(),(idx[0,idx[1]]==idx[1,idx[0]]).mean(),(1/(p*p).sum(2)).mean()])
    if seed==1:np.savez('example.npz',p=p,idx=idx,T=T,perm=perm)
    W=scaled(data['N'][:-1],data['Y'])
    rules={k:net.rule(k) for k in ['soft','hard','uniform']}
    for name,route in [('xy',[0]*4+[1]*4),('yx',[1]*4+[0]*4),('zigzag',[0,1]*4)]:
        goal=path(data['M'],data['X'][-1],route)
        _,_,A,H,U,V=sample(r,1+goal[...,0],goal[...,1],0.)
        def loss(q):
            w=m['w']+((q+data['origin'])@m['B'])[:,:,None,:]
            u,v=rollout(A[1],H[1],w)
            return rel(np.stack([u,v]),np.stack([U,V]))
        known=path(W,data['N'][-1],route)
        rows.append([seed,name,'known',loss(known),0])
        for mode,F in rules.items():
            z=x[-1].ravel()
            for d in route:z=F[d]@z
            z=z.reshape(256,2)[inv].reshape(16,16,2)
            rows.append([seed,name,mode,loss(z),rel(z,known)])
    return history,rows
if __name__=='__main__':
    with Pool(2) as pool:out=pool.map(run,range(1,17))
    for i,(name,head) in enumerate([('history','seed n correct mass commute effective'),('results','seed route mode error difference')]):
        with open(name+'.csv','w') as f:
            w=csv.writer(f);w.writerow(head.split())
            for pair in out:w.writerows(pair[i])
