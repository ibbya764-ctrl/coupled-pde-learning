from physical import *
from connection import change,rot,step
def gen(seed):
    m=np.load('model%d.npz'%seed);d=np.load('data%d.npz'%seed)
    r=np.random.default_rng(2010000+seed)
    theta=r.normal(0,.21,(2,16,16))
    M=change(rot(theta),rot(r.uniform(-np.pi,np.pi,(16,16))))
    def enc(f):
        x,y,*_=sample(r,1+f[...,0].reshape(-1,16),f[...,1].reshape(-1,16),.003)
        return infer(x,y,m['w'],m['B'],8).mean(2).reshape(f.shape)-d['origin']
    Y=np.stack([enc(np.stack([step(M,f,j) for f in d['X'][:-1]])) for j in range(2)],1)
    np.savez('rough%d.npz'%seed,M=M,Y=Y)
if __name__=='__main__':
    with Pool(3) as pool:pool.map(gen,range(1,17),chunksize=1)
