from physical import *
from connection import rot,change,step
def gen(seed):
    m=np.load('model%d.npz'%seed)
    d=np.load('data%d.npz'%seed)
    r=np.random.default_rng(1980000+seed)
    M=change(rot(np.zeros((2,16,16))),rot(r.uniform(-np.pi,np.pi,(16,16))))
    def enc(f):
        x,y,*_=sample(r,1+f[...,0].reshape(-1,16),f[...,1].reshape(-1,16),.003)
        return infer(x,y,m['w'],m['B'],8).mean(2).reshape(f.shape)-d['origin']
    Y=np.stack([enc(np.stack([step(M,x,j) for x in d['X'][:-1]])) for j in range(2)],1)
    np.savez('flat%d.npz'%seed,M=M,Y=Y)
if __name__=='__main__':
    with Pool(3) as pool:pool.map(gen,range(1,17),chunksize=1)
