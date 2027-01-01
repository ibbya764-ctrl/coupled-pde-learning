"""Python 3, numpy scipy matplotlib. Run from a writable directory."""
import numpy as np, matplotlib.pyplot as plt, csv
from scipy.sparse import coo_matrix
from scipy.ndimage import gaussian_filter,convolve,label
N=64
Y,X=np.indices((N,N))
r=np.hypot(X-32,Y-32)
sector=(np.arctan2(Y-32,X-32)*8/np.pi%16).astype(int)
def grow(seed,power):
    # Discrete stochastic growth. Approximate diffusion with absorbing aggregate and outer reservoir.
    rng=np.random.default_rng(seed)
    b=r<=2
    c=np.ones_like(r)
    kernel=np.array([[0,1,0],[1,0,1],[0,1,0]])
    for t in range(175):
        c[b]=0
        for _ in range(10):
            c[1:-1,1:-1]=.25*(c[2:,1:-1]+c[:-2,1:-1]+c[1:-1,2:]+c[1:-1,:-2])
            c[b]=0
        k=convolve(b.astype(int),kernel,mode='constant')
        p=(~b)*(k>0)*c**power
        b.flat[rng.choice(N*N,p=p.ravel()/p.sum())]=True
    print(seed,r[b].max()) if power else None;return b,((k>=3)&b).sum()
from scipy.sparse import block_diag
src=np.stack([np.hypot(X-32-a,Y-32-b)<=3 for a,b in [(16,0),(0,16),(-16,0),(0,-16)]]).reshape(4,-1)
target=(r<=2).ravel()
def operator(D):
    i=np.arange(N*N).reshape(N,N)
    rows=[];cols=[];vals=[]
    for axis in (0,1):
        j=np.roll(i,1,axis)
        c=(D+np.roll(D,1,axis))/2
        rows.extend([i,j,i,j]);cols.extend([j,i,i,j]);vals.extend([c,c,-c,-c])
    L=coo_matrix((np.ravel(vals),(np.ravel(rows),np.ravel(cols)))).tocsr()
    return L
def evolve(D,dt,T,init=None):
    # Independent source trials for each member of a batch
    L=block_diag([operator(d) for d in D],format='csr')
    shape=(len(D),N*N,4)
    V=np.zeros(shape);w=V.copy()
    if init is not None:
        V[:]=init[0][:,:,None];w[:]=init[1][:,:,None]
    V=np.maximum(V,src.T).reshape(-1,4); w=w.reshape(-1,4)
    m=V*0;hit=np.full((len(D),4),T,dtype=float)
    for n in range(round(T/dt)):
        if n%2==0:
            crossed=V.reshape(shape)[:,target].mean(1)>.5
            hit[crossed]=np.minimum(hit[crossed],n*dt)
        m+=dt*(.1*V**2*(1-m)-.003*m)
        V,w=V+dt*(L@V+4*V*(1-V)*(V-.16)-w),w+dt*.025*(V-2*w)
        if n==round(8/dt)-1: early=(V.copy(),w.copy())
    assert np.isfinite(V).all()
    return hit,m,early
def trial(seed,dt):
    b,_=grow(seed,1)
    d=.42+2.3*gaussian_filter(b.astype(float),.85,mode='wrap')
    base,m,(v,w)=evolve([d],dt,32)
    traces=m.T.reshape(4,N,N)
    # Keep total conductivity fixed, trace from past isolated events
    def prepare(t):
        p=d*(1+1.5*t)
        return p*d.mean()/p.mean()
    ds=[prepare(t) for t in traces]+[prepare(traces.mean(0))]+[prepare(np.roll(t,32,axis=1)) for t in traces]
    gated=evolve(ds,dt,32)[0]
    direct=evolve([d]*4,dt,32,(v.T,w.T))[0]
    blank=np.broadcast_to(base,(4,4))
    matrices=np.stack([blank,gated[:4],np.broadcast_to(gated[4],(4,4)),gated[5:],direct])
    print(seed,matrices.mean((1,2)),np.diagonal(matrices,axis1=1,axis2=2).mean(1),flush=True)
    np.savez('seed%d_%g.npz'%(seed,dt),times=matrices,trace=traces,D=d)
if __name__=='__main__':
    import sys
    for i in range(int(sys.argv[1])):trial(i,float(sys.argv[2]))
