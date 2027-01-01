from links import *
def prepare(seed):
    r=np.random.default_rng(2050000+seed)
    data=np.load('data%d.npz'%seed)
    perm=r.permutation(256)
    for kind in ['flat','curved','rough']:
        d=data if kind=='curved' else np.load(kind+'%d.npz'%seed)
        X=data['N'][:-1].reshape(24,256,2)[:,perm]
        Y=d['Y'].reshape(24,2,256,2)[:,:,perm]
        net=Links()
        for a,b in zip(X,Y):net.update(a,b)
        ix=net.L.argmax(-1)
        W=net.W[np.arange(2)[:,None],np.arange(256),ix]
        np.savez('cache%d%s.npz'%(seed,kind),ix=ix,W=W,perm=perm)
if __name__=='__main__':
    with Pool(3) as pool:pool.map(prepare,range(1,17))
