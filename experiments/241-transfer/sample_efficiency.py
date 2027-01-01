from delay import *
def trial(seed):
    d=np.load(f'pair{seed}.npz');m=np.load(f'model{seed}.npz')
    G,X,Y,U,V=[d[k] for k in ['G','X','Y','U','V']]
    r=np.random.default_rng(243000+seed)
    _,_,a,b,u,v=sample(r,1+d['y'].reshape(-1,16,2)[...,0],d['y'].reshape(-1,16,2)[...,1],0.)
    init=transfer(adaptive(G[:16],X[:16],Y[:16]),G[16:])
    rows=[]
    for mode in ['scratch','prior']:
        W0=init if mode=='prior' else np.zeros_like(init)
        for n in [0,1,2,4]:
            W=W0.copy()
            if n:
                C=U[:n]/.12;D=V[:n]/.12
                gram=(C[...,None]*C[...,None,:]).mean(0)
                cross=(D[...,None]*C[...,None,:]).mean(0)
                for t in range(100):W+=.8*(cross-W@gram)
            p=action(W,X[16:])
            coeff=m['w']+((p+d['origin']).reshape(-1,16,2)[:,:,None,:]@m['B'])
            wave=err(np.stack(rollout(a[1],b[1],coeff)),np.stack([u,v]))
            rows.append([seed,mode,n,err(p,Y[16:]),wave])
    return rows
if __name__=='__main__':save(trial,'samples','seed mode count state wave')
