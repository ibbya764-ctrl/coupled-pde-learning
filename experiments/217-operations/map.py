from train import *
def diagram(seed,epochs=32):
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
    x,y,_,ab,ba,_=d['orthtest']
    results=[]
    for mode in ['pooled','joint','adaptive','weak']:
        op=fit(True,mode)
        f=0
        for i in range(0,256,4):
            u,v,a,b=[np.roll(t,i,axis=0) for t in (x,y,ab,ba)]
            p=op(u,v)
            f+=((p-b)**2-(p-a)**2).sum(1)
        results.append(f/64/np.mean(((ab-ba)**2).sum(1)))
    return np.stack(results).reshape(4,16,16),stripe.reshape(16,16)
if __name__=='__main__':
    import matplotlib.pyplot as plt
    z,s=diagram(1)
    fig,axes=plt.subplots(1,4,figsize=(10,4.2))
    fig.subplots_adjust(left=.04,right=.96,top=.70,bottom=.16,wspace=.1)
    fig.text(.04,.9,'Which order does each site predict?',weight='bold',fontsize=17)
    fig.text(.04,.81,'Blue favours A then B. Red favours B then A. Pale cells show little preference.',fontsize=11)
    for ax,y,name in zip(axes,[np.where(s<8,1,-1),z[0],z[1],z[3]],['Target','Shared rule','Diffusion','Weaker diffusion']):
        ax.imshow(y,cmap='RdBu',vmin=-1,vmax=1,interpolation='nearest')
        ax.set_title(name,fontsize=11);ax.axis('off')
    fig.text(.04,.075,'Run 1 of 16    •    Each site tested with 64 held-out pairs of rotations and reflections',fontsize=10)
    fig.savefig('order.png',dpi=165)
    fig.savefig('check.png',dpi=74)
