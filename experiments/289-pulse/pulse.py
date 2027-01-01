from medium import *
def data(seed,kind):
    rng=np.random.default_rng(733700+seed)
    # reproduce generator, fresh independent test stream by advancing through smaller panel
    train,panel,_,_=setup(seed,True,kind)
    panel(123)
    x,y,r=panel(64)
    return x,y,r
def T(x):return x.swapaxes(-1,-2)
def edges(w):
    return w@T(w[nb[1]])
def react(C):
    return C+.5*(C-C@T(C)@C)
def step(C,H):
    return C@H[nb[1]]+T(C[nb[3]])@H[nb[3]]
def propagate(C,mode,steps=16,P=None):
    # each site indexes a block of 8 independent unit impulse experiments, one per source in row
    H=np.tile(np.eye(128).reshape(8,16,128),(8,1,1))
    out=[]
    prev=None
    for t in range(steps+1):
        back=H.reshape(64,16,8,16)[np.arange(64),:,np.arange(64)%8,:]
        out.append(back)
        v=step(C,H)
        if mode=='wave':prev,H=H,(v*.5 if prev is None else v-prev)
        elif mode=='memory':prev,H=H,(v*.5 if prev is None else v-P@prev)
        elif mode=='heat':H=.5*H+.25*v
        elif mode=='hop':H=C@H[nb[1]]
    return np.array(out)
def metrics(M,x,y,r,flip):
    z=np.einsum('bsi,sji->bsj',x,M)
    a=(y+r)/2;b=(y-r)/2
    def err(v):return 100*np.linalg.norm(z-v)/np.linalg.norm(v)
    return [err(r if flip else y),((z-a)*b).sum()/(b*b).sum(),(z*a).sum()/(a*a).sum(),err(y),err(r)]
def trial(job):
    seed,kind,k=job
    x,y,r=data(seed,kind)
    w=np.load(f'W_{seed}_{kind}_{k}.npy')
    C=edges(w)
    rows=[]
    for mode,n in [('hop',0),('heat',0),('wave',0),('wave',1),('wave',2),('wave',3),('heat',2),('hop',2)]:
        block=C
        for _ in range(n):block=react(block)
        a=propagate(block,mode)
        for t in [8,16]:
            rows.append([seed,kind,k,mode,n,t,*metrics(a[t],x,y,r,kind==1 and t==8)])
    return rows
if __name__=='__main__':
    for a in trial((1101,1,8)):print(*a[3:6],np.round(a[6:],3))
