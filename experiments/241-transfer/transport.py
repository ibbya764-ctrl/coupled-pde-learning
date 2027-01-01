from paired import *
def train(G,X,Y,mode='field',steps=100):
    if mode=='mismatch':G=np.roll(G,1,axis=1)
    H=(G.reshape(len(G),256,4,1)*X[:,:,None,:]/.12).reshape(len(G),256,8).transpose(1,0,2)
    D=H.transpose(0,2,1)
    R=D@H/len(G);B=D@Y.transpose(1,0,2)/(.12*len(G))
    C=np.zeros((256,8,2))
    for _ in range(steps):
        update=.6*(B-R@C)
        if mode=='pooled':C+=update.mean(0)
        elif mode=='local':C+=update
        else:C+=update+.045*lap(C[None])[0]
    return C
def transfer(C,G):
    return ((G.reshape(len(G),256,1,4)@C.reshape(256,4,4))[...,0,:]).reshape(G.shape).swapaxes(-1,-2)
def adapt(W,u,v):
    # Minimum-change correction with a small denominator regularizer.
    return W+(v-action(W,u))[...,None]*u[...,None,:]/(.0002+(u*u).sum(-1)[...,None,None])
def trial(seed):
    d=np.load(f'pair{seed}.npz');m=np.load(f'model{seed}.npz')
    G,X,Y,U,V=[d[k] for k in ['G','X','Y','U','V']]
    r=np.random.default_rng(243000+seed)
    y=d['y'].reshape(-1,16,2)
    _,_,a,b,u,v=sample(r,1+y[...,0],y[...,1],0.)
    T=G[16:];x=X[16:];goal=Y[16:]
    inside=(d['stripe']%8>=2)&(d['stripe']%8<=5)
    rows=[]
    def score(mode,n,pairs,W):
        p=action(W,x)
        coeff=m['w']+((p+d['origin']).reshape(-1,16,2)[:,:,None,:]@m['B'])
        physical=err(np.stack(rollout(a[1],b[1],coeff)),np.stack([u,v]))
        vals=[err(p,goal),err(p[:,inside],goal[:,inside]),err(p[:,~inside],goal[:,~inside]),physical]
        assert np.isfinite(vals).all()
        rows.append([seed,mode,n,pairs,*vals])
    for mode in ['scratch','unchanged','direct','pooled','local','mismatch','rotations','field','swap']:
        if mode in ['scratch','unchanged','direct']:
            W={'scratch':np.zeros_like(T),'unchanged':np.broadcast_to(np.eye(2),T.shape),'direct':T}[mode];n=0
        else:
            ix=np.arange(0,16,2) if mode=='rotations' else np.arange(16)
            n=len(ix)
            C=train(G[ix],X[ix],Y[ix],mode)
            if mode=='swap':C=np.roll(C,128,axis=0)
            W=transfer(C,T)
        for k in range(5):
            if k in [0,1,2,4]:score(mode,n,k,W)
            if k<4:W=adapt(W,U[k],V[k])
    for n in [1,2,4,8]:
        score('field',n,0,transfer(train(G[:n],X[:n],Y[:n]),T))
        score('local',n,0,transfer(train(G[:n],X[:n],Y[:n],'local'),T))
    return rows
if __name__=='__main__':save(trial,'transfer','seed mode training examples state interior outer wave')
