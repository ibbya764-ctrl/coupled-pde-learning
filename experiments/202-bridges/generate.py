from physical import *
from connection import change,rot,step
def gen(seed):
    m=np.load('model%d.npz'%seed)
    r=np.random.default_rng(1820000+seed)
    def encode(f):
        x,y,*_=sample(r,1+f[...,0].reshape(-1,16),f[...,1].reshape(-1,16),.003)
        return infer(x,y,m['w'],m['B'],8).mean(2).reshape(f.shape)
    origin=encode(np.zeros((8,16,2))).mean((0,1))
    angle=np.zeros((2,16,16))
    angle[1]=.42*np.sin(np.arange(16)[:,None]*np.pi/8+r.uniform(0,6.28))
    M=change(rot(angle),rot(r.uniform(-np.pi,np.pi,(16,16))))
    phi=r.uniform(-np.pi,np.pi,(25,16,16));radius=.21*np.sqrt(r.random(phi.shape))
    X=np.stack([radius*np.cos(phi),radius*np.sin(phi)],-1)
    N=encode(X)-origin
    Y=np.stack([encode(np.stack([step(M,f,d) for f in X[:-1]]))-origin for d in [0,1]],axis=1)
    np.savez('data%d.npz'%seed,M=M,X=X,N=N,Y=Y,origin=origin)
if __name__=='__main__':
    with Pool(3) as pool:pool.map(gen,range(1,17),chunksize=1)
