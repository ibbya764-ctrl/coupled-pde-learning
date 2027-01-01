import numpy as np, csv
from multiprocessing import Pool
def err(x,y):return np.linalg.norm(x-y)/np.linalg.norm(y)
dt=.25
def movie(r,n,c,ks,times):
    # Exact characteristic solutions, spatial grid spacing 1.
    t=np.array(times)[:,None,None,None,None]
    k=np.asarray(ks)[None,None,None,:,None]*np.pi/8
    phase=r.uniform(0,2*np.pi,(2,n,16,len(ks),1))
    x=np.arange(16)
    arg=k*(x-c[None,None,:,None,None]*t)+phase[0]
    arg2=k*(x+c[None,None,:,None,None]*t)+phase[1]
    a=np.cos(arg).sum(-2)/np.sqrt(len(ks));b=np.cos(arg2).sum(-2)/np.sqrt(len(ks))
    dy=((np.sin(arg)-np.sin(arg2))*k).sum(-2)/np.sqrt(len(ks))*c[:,None]
    return a+b,a-b,dy
def inputs(u,v):
    return np.stack([np.roll(f,j,-1) for f in [v,u] for j in [-2,-1,0,1,2]]+[np.roll(v,j,-2) for j in [-1,1]],-1)
def predict_rate(u,v,w):
    return (inputs(u,v)*w).sum(-1)
def measure(U,V,der,w):
    y=predict_rate(U[0],V[0],w)
    u,v=U[1],V[1];a,b=U[0],V[0]
    for _ in range(12):
        a,b,u,v=u,v,a+2*dt*predict_rate(u,v,w),b+2*dt*predict_rate(v,u,w)
    return err(y,der[0]),err(u,U[-1])
