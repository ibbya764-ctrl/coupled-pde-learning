import numpy as np
def lap(u):
    return sum(np.roll(u,j,k) for j in [-1,1] for k in [-2,-1])-4*u
def heat(x,n):
    for _ in range(n):x=x+.18*lap(x)
    return x
def advance(x,y,d,H,sens=False):
    # a height and a velocity field, plus sensitivities to a common conductivity offset
    if sens:p=np.zeros_like(y);q=p
    for _ in range(H):
        l=lap(y)
        if sens:p,q=q,2*q-p+d*lap(q)+l
        x,y=y,2*y-x+d*l
    return (y,q) if sens else y
def starts(f,H):
    return f[:,:-H-1],f[:,1:-H],f[:,H+1:]
def fit(f,h=4,mix=6,adaptive=True):
    # local error-driven conductivity update. smooth the signed eligibility and its energy
    d=np.zeros(f.shape[-2:])
    for H in ([1]+[h]*4 if h>1 else [1]):
        x,y,t=starts(f,H)
        pred,q=advance(x,y,d,H,True)
        a,b=np.stack([((t-pred)*q).mean((0,1)),(q*q).mean((0,1))])
        if mix==-1:a,b=a.mean(),b.mean()
        elif mix:a,b=heat(np.stack([a,b]),mix)
        update=a/(b+1e-7)
        d=np.clip(d+(1 if H==1 else .75)*update,0,.48)
        if adaptive and mix>0:
            # error-dependent smoothing. repeated neighbour exchange, attenuate across large jumps
            for _ in range(2):
                step=0
                for axis in (0,1):
                    diff=np.roll(d,1,axis)-d
                    flux=.18*diff/(1+(diff/.035)**2)
                    step+=flux-np.roll(flux,-1,axis)
                d+=step
    return d
def roll(f,d,H=12):return advance(f[:,-2],f[:,-1],d,H)
def score(f,d,H=4):
    x,y,t=starts(f,H)
    return ((advance(x,y,d,H)-t)**2).mean((0,1))
def rel(x,y):return np.linalg.norm(x-y)/np.linalg.norm(y)
class Field:
    def __init__(self,h=4,mix=6,adaptive=True,mode='bank'):
        self.h,self.mix,self.adaptive,self.mode=h,mix,adaptive,mode
        self.archive=[]
    def see(self,f):
        d=fit(f,self.h,self.mix,self.adaptive)
        if self.mode=='none':return d,-1,True
        if self.mode=='overwrite':
            self.archive=[(d,1)];return d,0,True
        if self.archive:
            stack=np.stack([w for w,n in self.archive]+[d])
            # replay four visible steps under each stored conductivity
            x,y,t=starts(f,4)
            residual=advance(x[None],y[None],stack[:,None,None],4)-t
            losses=(residual**2).mean((1,2))
            risks=losses.mean((1,2))
            k=risks[:-1].argmin()
            w,n=self.archive[k]
            if risks[k]<=1.35*risks[-1]+1e-7 or len(self.archive)>=6:
                if self.mode=='frozen':return w,k,False
                if self.mode=='gate':
                    a,b=heat(losses[[k,-1]],4)
                    weight=np.clip((a-b)/(a+b+1e-8),0,1)
                    output=(1-weight)*w+weight*d
                else:output=(n*w+d)/(n+1)
                if risks[k]<=1.35*risks[-1]+1e-7:
                    self.archive[k]=((n*w+d)/(n+1),n+1)
                return output,k,False
        self.archive.append((d,1));return d,len(self.archive)-1,True
