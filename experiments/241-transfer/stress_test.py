from transport import *
def adaptive(G,X,Y):
    H=(G.reshape(len(G),256,4,1)*X[:,:,None,:]/.12).reshape(len(G),256,8).transpose(1,0,2)
    D=H.transpose(0,2,1);R=D@H/len(G);B=D@Y.transpose(1,0,2)/(.12*len(G))
    C=np.zeros((256,8,2))
    for t in range(100):
        grid=C.reshape(16,16,8,2)
        laplace=np.zeros_like(grid)
        for axis in [0,1]:
            delta=np.roll(grid,1,axis)-grid
            if t>=15:delta/=1+((delta**2).sum((-2,-1),keepdims=True)/.5)**2
            laplace+=delta-np.roll(delta,-1,axis)
        C+=.6*(B-R@C)+.045*laplace.reshape(C.shape)
    return C
def test(seed):
    d=np.load(f'pair{seed}.npz');m=np.load(f'model{seed}.npz')
    G,X,Y=[d[k] for k in ['G','X','Y']]
    r=np.random.default_rng(246000+seed)
    order=r.permutation(16)
    # Only the simulator and evaluator know the two delays.
    delay=r.integers(4,size=16)[d["block"]]
    sites=np.arange(256);times=np.arange(3,16)
    target=order[times[:,None]-delay]
    a,b=X[target,sites],Y[target,sites]
    candidates=np.stack([G[order[times-j]] for j in range(4)])
    y=d['y'].reshape(-1,16,2)
    _,_,u,v,T,U=sample(r,1+y[...,0],y[...,1],0.)
    rows=[]
    def score(mode,n,C,acc=-1):
        p=action(transfer(C,G[16:]),X[16:])
        coeff=m['w']+((p+d['origin']).reshape(-1,16,2)[:,:,None,:]@m['B'])
        wave=err(np.stack(rollout(u[1],v[1],coeff)),np.stack([T,U]))
        rows.append([seed,mode,n,acc,err(p,Y[16:]),wave])
    for n in [2,4,8,16]:
        score('paired_adaptive',n,adaptive(G[:n],X[:n],Y[:n]))
        for kind in ['local','field']:score(kind,n,train(G[:n],X[:n],Y[:n],kind))
    score('known_delay',13,adaptive(G[target,sites],a,b),1)
    score('zero_delay',13,adaptive(candidates[0],a,b),np.mean(delay==0))
    for method in ['local','field']:
        energies=[]
        for candidate in candidates:
            C=train(candidate[:9],a[:9],b[:9],method)
            pred=action(transfer(C,candidate[9:]),a[9:])
            energies.append(((pred-b[9:])**2).mean((0,2)))
        E=np.array(energies)
        if method=='field':
            for _ in range(3):E+=.16*lap(E[...,None])[...,0]
        pick=E.argmin(0)
        aligned=candidates[pick[:,None],np.arange(13),sites[:,None]].transpose(1,0,2,3)
        score('infer_'+method,13,adaptive(aligned,a,b),np.mean(pick==delay))
    return rows
if __name__=='__main__':save(test,'delay','seed mode n accuracy state wave')
