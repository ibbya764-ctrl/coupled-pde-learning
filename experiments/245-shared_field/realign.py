from model import *
def calibrate(encoded,x,y,mode):
    h=(encoded[:,:,:,None]*x[:,:,None,:]).reshape(len(x),256,8).transpose(1,0,2)
    D=h.transpose(0,2,1);R=D@h/len(x);b=D@y.transpose(1,0,2)/len(x)
    W=np.zeros_like(b)
    for _ in range(120):
        u=.46*(b-R@W)
        if mode=='global':W+=u.mean(0)
        elif mode=='local':W+=u
        else:W+=u+.095*lap(W[None])[0]
    return W.reshape(256,4,2,2).swapaxes(-1,-2).reshape(256,4,4)
def trial(seed):
    d=dict(np.load(f'world{seed}.npz'));a,b,x,y,basis=oscillator(seed)
    V=pretrain(d)
    Q=np.linalg.qr(np.random.default_rng(253000+seed).normal(size=(4,4)))[0]
    def mix(f):return f.reshape(len(f),256,4)@Q
    # Independent training impulses at the target. No source or composite labels.
    r=np.random.default_rng(255000+seed)
    def unit():
        theta=r.uniform(-np.pi,np.pi,(16,256))
        return np.stack([np.cos(theta),np.sin(theta)],-1)
    def sense(z):return (z@basis+r.normal(0,.025,(*z.shape[:-1],16)))@basis.T/8
    c,s=unit().transpose(2,0,1)
    M=np.stack([c,-s,s,c],-1).reshape(16,256,2,2)
    M[...,1]+=r.uniform(-.6,.6,(16,256,1))*M[...,0]
    M[...,1]*=r.uniform(.68,1.12,(16,256,1))
    inp=unit();target=sense(action(M,inp));inp=sense(inp)
    code=mix(M)+r.normal(0,.012,(16,256,4))
    rows=[]
    for n in [1,4,16]:
        for mode in ['local','field','global','mismatch']:
            X=code[:n] if mode!='mismatch' else np.roll(code[:n],1,axis=1)
            W=calibrate(X,inp[:n],target[:n],mode)
            def decode(f):return (mix(f)[:,:,None,:]@W)[:,:,0].reshape(f.shape)
            A,B=decode(a),decode(b)
            pred=action(combine(V,A,B),x)
            direct=action(B,action(A,x))
            rows.append([seed,mode,n,err(pred@basis,y@basis),err(direct@basis,y@basis),err(W,np.broadcast_to(Q.T,W.shape))])
    return rows
if __name__=='__main__':save(trial,'realign','seed mode n learned explicit matrix')
