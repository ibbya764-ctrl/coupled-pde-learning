from bridges import *
def check(seed):
    net=np.load('cache%dcurved.npz'%seed);P=net['perm']
    data=np.load('data%d.npz'%seed)
    X=data['N'][:-1].reshape(24,256,2)[:,P]
    Y=data['Y'].reshape(24,2,256,2)[:,:,P]
    r=np.random.default_rng(2060000+seed);h=(r.random((2,16,16))<.15).reshape(2,256)[:,P]
    model=Links()
    for a,b in zip(X,Y):model.update(a,np.where(h[...,None],0,b))
    idx=model.L.argmax(2)
    mat=model.W[np.arange(2)[:,None],np.arange(256),idx]
    assert np.array_equal(idx[~h],net['ix'][~h])
    assert np.allclose(mat[~h],net['W'][~h])
    I,W=observed(h,idx,mat)
    routes=discover(I,W)
    J,F=complete(I,W,routes)
    # An arbitrary relabelling should not affect the path completion.
    p=r.permutation(256);inv=np.argsort(p)
    I2=np.where(I[:,p]>=0,inv[I[:,p]],-1)
    J2,F2=complete(I2,W[:,p],discover(I2,W[:,p]))
    assert np.array_equal(J2,np.where(J[:,p]>=0,inv[J[:,p]],-1))
    assert np.allclose(F2,F[:,p])
    # A null graph with two unrelated permutations
    fake=np.stack([r.permutation(256) for _ in range(2)])
    null=discover(*observed(h,fake,mat))
    return [[seed,str(routes),sum(map(len,null))]]
if __name__=='__main__':save(check,'verification','seed words null')
