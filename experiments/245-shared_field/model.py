from learner import *
def fit_bridge(D,x,y,adaptive=True):
    # Predict the next wave code from a single observed action and current code.
    h=(D.reshape(16,256,4,1)*x[:,:,None,:]).reshape(16,256,8).transpose(1,0,2)
    T=h.transpose(0,2,1)
    R=T@h/16;b=T@y.transpose(1,0,2)/16
    W=np.zeros_like(b)
    for t in range(100):
        g=W.reshape(16,16,8,2);net=np.zeros_like(g)
        for i in (0,1):
            q=np.roll(g,1,i)-g
            if adaptive and t>=15:q/=1+((q*q).sum((-1,-2),keepdims=True)/.5)**2
            net+=q-np.roll(q,-1,i)
        W+=.6*(b-R@W)+.045*net.reshape(W.shape)
    return W.reshape(256,4,2,2)
def pretrain(d,mode='field',n=40,steps=100):
    x,y=d['x'],d['y']
    C=fit_bridge(d['D'],x[:16],y[:16],mode!='fixed')
    if mode=='swapped':C=np.roll(C,128,axis=0)
    H=features(d['A'][:n],d['B'][:n]).transpose(1,0,2)
    if mode=='shuffled':H=np.roll(H,1,axis=1)
    X=x[16:16+n].transpose(1,0,2)
    Y=y[16:16+n].transpose(1,0,2)
    # Rows of L turn latent components into two predicted wave coordinates.
    L=np.einsum('snd,skdo->snko',X,C)
    V=np.zeros((256,16,4))
    rate=.6
    for t in range(steps):
        A=H@V
        E=Y-(A[:,:,None,:]@L)[:,:,0,:]
        R=(L@E[...,None])[...,0]
        change=H.transpose(0,2,1)@R/n
        if mode=='pooled':V+=rate*change.mean(0)
        else:
            if mode!='local':V+=.08*lap(V[None])[0]
            V+=rate*change
    assert np.isfinite(V).all()
    return V
def oscillator(seed):
    # Independent target world. Signals are mixtures of cosine and sine.
    r=np.random.default_rng(248000+seed)
    t=np.arange(16)*np.pi/8
    basis=np.stack([np.cos(t),np.sin(t)])
    def read(c):
        signal=c@basis
        return (signal+r.normal(0,.025,signal.shape))@basis.T/8
    def unit(shape):
        a=r.uniform(-np.pi,np.pi,shape)
        return np.stack([np.cos(a),np.sin(a)],-1)
    def impulse():
        c,s=unit((12,256)).transpose(2,0,1)
        M=np.stack([c,-s,s,c],-1).reshape(12,256,2,2)
        M[...,1]+=r.uniform(-.6,.6,(12,256,1))*M[...,0]
        M[...,1]*=r.uniform(.68,1.12,(12,256,1))
        x=unit((8,12,256));q=read(action(M,x));p=read(x)
        F=np.zeros_like(M)
        for _ in range(36):F+=.95*((q-action(F,p))[...,None]*p[...,None,:]).mean(0)
        return M,F
    A,a=impulse();B,b=impulse()
    x=unit((12,256))
    return a,b,read(x),action(B,action(A,x)),basis
if __name__=='__main__':
 d=dict(np.load('world1.npz'));a,b,x,y,_=oscillator(1)
 for mode in ['field','pooled','local','shuffled']:
    V=pretrain(d,mode);print(mode,abs(V).max(),err(action(combine(V,a,b),x),y))
