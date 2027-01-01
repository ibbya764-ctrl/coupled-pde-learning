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
