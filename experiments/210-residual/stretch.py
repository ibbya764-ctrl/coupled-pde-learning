from continuous import *
from connection import change,rot,step
def create(seed):
    r=np.random.default_rng(210000+seed)
    m=np.load(f'model{seed}.npz');d=np.load(f'data{seed}.npz')
    P=np.load(f'cache{seed}curved.npz')['perm']
    # Fixed random changes of basis at every site. Products telescope on exact paths.
    A=rot(r.uniform(-np.pi,np.pi,(16,16)))
    B=np.broadcast_to(np.eye(2),(16,16,2,2)).copy()
    B[...,0,1]=r.uniform(-.56,.56,(16,16))
    z=r.uniform(-.24,.24,(16,16))
    B[...,0,0]=np.exp(z);B[...,1,1]=np.exp(-z)
    Q=A@B@A.swapaxes(-1,-2)
    M=np.stack([np.roll(Q,-1,j)@d['M'][j]@np.linalg.inv(Q) for j in (0,1)])
    def enc(f):
        x,y,*_=sample(r,1+f[...,0].reshape(-1,16),f[...,1].reshape(-1,16),.003)
        return infer(x,y,m['w'],m['B'],8).mean(2).reshape(f.shape)-d['origin']
    Y=np.stack([enc(np.stack([step(M,f,j) for f in d['X'][:-1]])) for j in range(2)],1)
    net=Links()
    for x,y in zip(d['N'][:-1].reshape(24,256,2)[:,P],Y.reshape(24,2,256,2)[:,:,P]):net.update(x,y)
    ix=net.L.argmax(-1)
    W=net.W[np.arange(2)[:,None],np.arange(256),ix]
    print(seed,(ix!=np.load(f'cache{seed}curved.npz')['ix']).sum(),flush=True)
    np.savez(f'stretch{seed}.npz',M=M,W=W,ix=ix)
if __name__=='__main__':
    with Pool(3) as pool:pool.map(create,range(1,17))
