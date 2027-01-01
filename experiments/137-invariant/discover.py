from experiment import *
def units(x):return x/np.maximum(1e-12,norm(x)[...,None])
def sample(r,n):return units(r.normal(size=(n,4))).reshape(-1,2,2)*np.sqrt(2)
def features(x,d):
    if d==1:return x
    return (x[:,:,None]*x[:,None,:]).reshape(len(x),16)
def field(r,x,d,isolate=False):
    # A low-response direction on difficult trials. A common initial vector fixes sign.
    z=units(features(x,d))
    z=z[:len(z)//64*64].reshape(-1,8,8,z.shape[-1])
    H=np.einsum('tijk,tijl->ijkl',z,z)/len(z)
    w=np.broadcast_to(units(r.normal(size=z.shape[-1])),z.shape[1:]).copy()
    if d==2:
        w=w.reshape(8,8,4,4);w=units((w+w.swapaxes(-1,-2)).reshape(8,8,16))
    for _ in range(240):
        w-=1.4*np.einsum('ijkl,ijl->ijk',H,w)
        if not isolate:w=diffuse(w)
        w=units(w)
    return units(w.mean((0,1)))
def report(ops,e,dec,x,A,steps=160):
    L=linear(ops,x)
    u=settle(L,np.tile(e,2),steps)
    internal=norm((L@u[...,None])[...,0]-np.tile(e,2))/2
    Y=dec(u);I=np.eye(2)
    observed=np.sqrt((((Y@A-I)**2+(A@Y-I)**2).sum((-1,-2)))/4)
    return internal,observed
def setup_world(seed):
    r,enc,dec=setup(seed+30000)
    W=train(r,enc,'rich');e=neutral(W,enc(family(r,64,'new').reshape(8,8,2,2)))
    A=sample(r,8192);x=enc(A)
    f,g=report(W.mean((0,1)),e,dec,x,A)
    return r,enc,dec,W.mean((0,1)),e,x,f,g
def trial(seed):
    r,enc,dec,W,e,x,f,g=setup_world(seed)
    B=sample(r,2048);y=enc(B);_,t=report(W,e,dec,y,B)
    det=np.linalg.det(B);rows=[]
    for name,scores,d in [('linear',f,1),('shuffled',r.permutation(f),2),('isolated',f,2),('observed',g,2),('internal',f,2)]:
        order=np.argsort(scores)[::-1]
        w=field(r,x[order[:1024]],d,name=='isolated')
        val=features(y,d)@w
        ratio=np.mean(val[t>.35]**2)/np.mean(val[t<.05]**2)
        # independent evaluation. No determinant values enter training or scaling.
        coef=features(e[None],d)@w
        pred=val/coef[0]
        rows.append([seed,name,abs(np.corrcoef(val,det)[0,1]),ratio,np.linalg.norm(pred-det)/np.linalg.norm(det),np.mean(t[abs(val)<=np.quantile(abs(val),.1)]>.35)])
    return rows
if __name__=='__main__':save(trial,'discover','seed method corr ratio relative hard')
