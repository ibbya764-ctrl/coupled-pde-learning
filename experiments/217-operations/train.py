from physical import *
def rel(a,b):return np.linalg.norm(a-b)/np.linalg.norm(b)
def run(seed):
    d=np.load(f'world{seed}.npz');m=np.load(f'model{seed}.npz')
    r=np.random.default_rng(218000+seed)
    adj=np.arange(256).reshape(16,16)
    nb=np.stack([np.roll(adj,j,i).ravel() for i in range(2) for j in [1,-1]])
    visible=r.random(256)>.25
    U=r.normal(size=(8,96))*.45;bias=r.normal(size=96)*.65
    def feats(x,y,mode):
        if mode=='linear':return np.concatenate([x,y],-1)
        if mode=='tanh':return np.tanh(np.concatenate([x,y],-1)@U+bias)
        return (x[...,None]*y[...,None,:]).reshape(*x.shape[:-1],16)
    def train(mode,repeat=32):
        a,b,c=d['rot' if mode=='rot' else 'orth']
        if mode=='shuffle':c=c.copy();c[:,visible]=np.roll(c[:,visible],1,axis=1)
        X=feats(a,b,mode)
        F=np.zeros((256,X.shape[-1],4))
        for epoch in range(repeat):
            for t in range(8):
                x=X[t]
                e=c[t]-(x[:,None,:]@F)[:,0]
                change=(.65*visible/(.01+(x*x).sum(1)))[:,None,None]*x[:,:,None]*e[:,None,:]
                if mode=='pooled':F+=change.mean(0)
                else:
                    if mode!='isolated':change+=.11*(F[nb].sum(0)-4*F)
                    F+=change
        return lambda x,y:(feats(x,y,mode)[:,None,:]@F)[:,0]
    rows=[]
    trained={mode:train(mode) for mode in ["linear","isolated","rot","shuffle","joint","pooled","tanh"]}
    for k in ['orth','shear']:
        x,y,z,ab,ba,abc=d[k+'test']
        Y=d[k+'true'][2].swapaxes(-2,-1).reshape(32,16,2)*.16
        _,_,A,B,C,D=sample(r,1+Y[...,0],Y[...,1],0.)
        def forecast_err(F):
            coeff=((F+d['origin'])@d['mix'].T).reshape(32,16,2)*.16
            w=m['w']+coeff[:,:,None,:]@m['B']
            return rel(np.stack(rollout(A[1],B[1],w)),np.stack([C,D]))
        for mode in ['linear','isolated','rot','shuffle','joint','pooled','tanh','sensor']:
            if mode=='sensor':p,q,l,h=ab,ba,abc,abc
            else:
                op=trained[mode]
                p=op(x,y);q=op(y,x);l=op(p,z);h=op(x,op(y,z))
            rows.append([seed,k,mode,rel(p,ab),rel(p[~visible],ab[~visible]),rel(p[visible],ab[visible]),rel(p-q,ab-ba),rel(l,abc),rel(h,abc),np.linalg.norm(l-h)/np.linalg.norm(abc),forecast_err(l)])
    return rows
if __name__=='__main__':save(run,'out','seed task mode pair unseen seen order triple right assoc wave')
