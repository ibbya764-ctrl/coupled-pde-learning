from online import *
def evolve(s,mode):
    k=1
    W=np.load(f'W_{s}_{k}_8.npy');V=W.copy()
    ids,x,y,r=panel(s,k)
    f=initial(W,ids,x[:,:,:1]);prev=None
    if mode.startswith('dense'):
        _,test,*_=setup(s,True,k);test(201)
        X=test(33)[0]
        a=X[np.arange(64)%8,np.arange(64),:,None]
        dense=W@(T(W)@a)
        if mode=='dense_equal':
            dense*=np.linalg.norm(f)/np.linalg.norm(dense)
        f=dense
    scale=np.random.default_rng(s+12000).uniform(.9,1.1,(64,1,1))
    rng=np.random.default_rng(s+21000)
    startnorm=np.linalg.norm(f)
    samples=[];trace=np.zeros_like(V)
    for t in range(256):
        if t==64:V*=scale
        if t==128:
            f.fill(0);prev.fill(0)
        C,M=load(V)
        nxt=M@step(C,f)
        g=f
        if mode=='spread_random':
            g=rng.normal(size=f.shape)
            g*=np.linalg.norm(f)/np.linalg.norm(g)
        if mode=='sparse_random':
            g=rng.normal(size=f.shape)
            g*=np.linalg.norm(f,axis=1,keepdims=True)/np.linalg.norm(g,axis=1,keepdims=True)
        if mode=='slow':
            trace+=.04*(update(V,g,.05,mode)-V-trace)
            V+=trace
        else:V=update(V,g,.05,mode)
        prev,f=f,nxt*.5 if prev is None else nxt-prev
        if t in [127,255]:
            samples.extend([probe(V,W,k,ids,x,y,r),np.linalg.norm(f)])
    return [s,mode,startnorm,*samples]
def trial(arg):return evolve(*arg)
if __name__=='__main__':
    with Pool(3) as pool,open('diversity.csv','w') as f:
        a=csv.writer(f);a.writerow('seed mode initial error128 norm128 error256 norm256'.split())
        for row in pool.imap(trial,[(s,m) for s in range(1301,1313) for m in ['live','slow','dense_equal','dense','sparse_random','spread_random']]):a.writerow(row);f.flush()
