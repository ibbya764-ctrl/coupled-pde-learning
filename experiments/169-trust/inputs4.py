from shapes import *
def extra(r,c,d,noise=.003):
    t=np.array([-dt,0,dt,2*dt,14*dt])[:,None,None,None,None]
    k=np.arange(1,5)[None,None,None,:,None]*np.pi/8
    p=r.uniform(0,2*np.pi,(2,*c.shape,4,1))
    def wave(s):return np.cos(k*(np.arange(16)-s[...,None,None]*t)+p.pop()).sum(-2)/2
    p=list(p)
    l=wave(d+c);h=wave(d-c)
    U,V=l+h,l-h
    a,b=[u[:4]+r.normal(0,noise,u[:4].shape) for u in [U,V]]
    X=np.stack([inputs(a[1],b[1]),inputs(b[1],a[1])],-2)
    Y=np.stack([(a[2]-a[0])/(2*dt),(b[2]-b[0])/(2*dt)],-1)
    return X,Y,a,b,U[-1],V[-1]
