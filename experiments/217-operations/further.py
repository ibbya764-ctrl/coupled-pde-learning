from train import *
def extra(seed,epochs=32):
    d=np.load(f'world{seed}.npz')
    r=np.random.default_rng(218000+seed)
    adj=np.arange(256).reshape(16,16)
    nb=np.stack([np.roll(adj,j,i).ravel() for i in range(2) for j in [1,-1]])
    visible=r.random(256)>.25
    stripe=(np.arange(256)//16-seed)%16
    reverse=stripe>=8
    inner=(stripe%8>=2)&(stripe%8<=5)
    U=r.normal(size=(8,96));U/=np.linalg.norm(U,axis=0)
    def features(x,y,mode):
        if mode=='even':
            t=np.concatenate([x,y],axis=-1)@U*.42
            f=np.tanh(.7+t)+np.tanh(.7-t)-2*np.tanh(.7)
            return f-f.mean(-1,keepdims=True)
        return (x[...,None]*y[...,None,:]).reshape(*x.shape[:-1],16)
    def fit(mixed,mode):
        a,b,c=d['orth']
        if mixed:a,b=np.where(reverse[:,None],b,a),np.where(reverse[:,None],a,b)
        X=features(a,b,mode)
        F=np.zeros((256,X.shape[-1],4))
        for t in range(epochs*8):
            x=X[t%8]
            e=c[t%8]-(x[:,None,:]@F)[:,0]
            delta=(.65*visible/(.000001+(x*x).sum(1)))[:,None,None]*x[:,:,None]*e[:,None,:]
            if mode=='pooled':F+=delta.mean(0)
            else:
                rate=.11 if mode!='weak' else .02
                if mode=='adaptive':
                    diff=F[nb]-F
                    weights=1/(1+((diff**2).sum((2,3))/2)**2)
                    F+=delta+.11*(weights[...,None,None]*diff).sum(0)
                    continue
                F+=delta+rate*(F[nb[0]]+F[nb[1]]+F[nb[2]]+F[nb[3]]-4*F)
        return lambda x,y:(features(x,y,mode)[:,None,:]@F)[:,0]
    rows=[]
    for mixed in [False,True]:
        for mode in (['even'] if not mixed else ['joint','pooled','weak','adaptive','even']):
            op=fit(mixed,mode)
            for k in ['orth','shear']:
                x,y,z,ab,ba,abc=d[k+'test']
                if mixed:x,y,abc=np.where(reverse[:,None],y,x),np.where(reverse[:,None],x,y),None
                p=op(x,y);q=op(y,x)
                rows.append([seed,('mixed_' if mixed else 'single_')+k,mode,rel(p,ab),rel(p[~visible],ab[~visible]),rel(p[inner],ab[inner]),rel(p[~inner],ab[~inner]),rel(p-q,ab-ba),rel(op(p,z),abc) if not mixed else -1])
    return rows
if __name__=='__main__':save(extra,'more','seed task mode pair unseen interior outer order triple_or_minus_one')
