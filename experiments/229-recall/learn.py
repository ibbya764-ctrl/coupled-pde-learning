from common import *
def forecast(a,b,W):
    p,q=a[1],b[1];u,v=a[2],b[2]
    for _ in range(12):
        p,q,u,v=u,v,p+2*dt*predict_rate(u,v,W),q+2*dt*predict_rate(v,u,W)
    return u,v
def sample(r,c,d,noise=.003):
    t=np.array([-dt,0,dt,13*dt])[:,None,None,None,None]
    k=np.arange(1,5)[None,None,None,:,None]*np.pi/8
    p=r.uniform(0,2*np.pi,(2,*c.shape,4,1))
    def wave(s):return np.cos(k*(np.arange(16)-s[...,None,None]*t)+p.pop()).sum(-2)/2
    p=list(p)
    l=wave(d+c);h=wave(d-c)
    U,V=l+h,l-h
    a,b=[u[:3]+r.normal(0,noise,u[:3].shape) for u in [U,V]]
    X=np.stack([inputs(a[1],b[1]),inputs(b[1],a[1])],-2)
    Y=np.stack([(a[2]-a[0])/(2*dt),(b[2]-b[0])/(2*dt)],-1)
    return X,Y,a,b,U[-1],V[-1]
def diffuse(s,n):
    if n<0:return s.mean(2,keepdims=True)
    for _ in range(n):s=.5*s+.25*(np.roll(s,1,2)+np.roll(s,-1,2))
    return s
def infer(x,y,w,B,n=-1):
    D=x@B.T
    H=D.swapaxes(-1,-2)
    stats=diffuse(H@np.concatenate([D,(y-x@w)[...,None]],-1),n)
    G,b=stats[...,:-1],stats[...,-1:]
    z=b*0
    step=1/(.0001+np.trace(G,axis1=-2,axis2=-1)[...,None,None])
    for _ in range(24):z+=step*(b-G@z)
    return z[...,0]
def train(seed,n=8,mode='standard'):
    r=np.random.default_rng(1600000+seed)
    w=np.zeros(12);B=np.empty((0,12));history=[];snap=[]
    last=-160
    for stage in range(2):
        for i in range(320):
            c=r.choice([.65,1.35],(2,16));d=r.choice([-.25,.25],c.shape)*stage
            if mode=='linked':d=(c-1)*(.25/.35)
            x,y,*_=sample(r,c,d)
            z=infer(x,y,w,B,n) if len(B) else np.zeros((2,16,1,0))
            e=y-(x@(w+z@B)[...,None])[...,0]
            glocal=(x.swapaxes(-1,-2)@e[...,None])[...,0]
            g=glocal.mean(2)
            w+=.13*g.mean((0,1))
            if len(B):
                z=np.broadcast_to(z,glocal.shape[:-1]+(len(B),))
                B+=.19*(z.reshape(-1,len(B)).T@glocal.reshape(-1,12))/(32*16)
                B=np.linalg.qr(B.T)[0].T
            history.append([seed,stage,i,len(B),np.mean(e**2)])
            if (mode not in ("patient","linked") or len(history)-last>=160) and (i+1)%40==0 and np.mean([a[-1] for a in history[-20:]])>.012 and len(B)<(1 if mode=='cap' else 4):
                last=len(history)
                # recruit a direction from one local residual
                B=np.linalg.qr(np.vstack([B,g[0,0]]).T)[0].T
        snap.append((w.copy(),B.copy()))
    return snap,history
if __name__=='__main__':
    s,h=train(0)
    print(np.array(h)[39::40]);print(s[-1])
