from discover import *
from connection import step
def fit(x,y,sparse):
    # rescale only the common amplitude
    x=x.reshape(len(x),512)/.105
    y=y.reshape(len(y),512)/.105
    W=np.zeros((512,512));P=W.copy()
    for i in range(140):
        R=y-x@P
        V=P+.024/len(x)*(x.T@R)
        if sparse:
            blocks=V.reshape(256,2,256,2)
            magnitude=np.sqrt((blocks**2).sum((1,3)))
            strength=.28 if i<70 else .045
            blocks*=np.maximum(0,1-.024*strength/(magnitude+1e-14))[:,None,:,None]
        P=V+i/(i+3)*(V-W);W=V
    return W
def mixed(seed):
    r=np.random.default_rng(1850000+seed)
    data,x,y,T,perm,inv=setup(seed)
    m=np.load('model%d.npz'%seed)
    # No source count or action labels enter fit.
    both=r.random(256)<.5
    ix=r.integers(2,size=256)
    co=np.eye(2)[ix].T.copy()
    co[:,both]=1/np.sqrt(2)
    truth=np.zeros((256,256),bool)
    for j in range(2):truth[T[j],np.arange(256)]=co[j]>0
    goal=np.stack([step(data['M'],data['X'][-1],d).reshape(256,2)[perm] for d in [0,1]])
    target=(goal*co[...,None]).sum(0)[inv].reshape(16,16,2)
    _,_,A,H,U,V=sample(r,1+target[...,0],target[...,1],0.)
    def loss(q):
        w=m['w']+((q+data['origin'])@m['B'])[:,:,None,:]
        u,v=rollout(A[1],H[1],w)
        return rel(np.stack([u,v]),np.stack([U,V]))
    Y=(y*co[None,:,:,None]).sum(1)
    out=[]
    for name in ['sparse','dense','shuffle']:
        W=fit(x[:-1],Y if name!='shuffle' else r.permutation(Y),name!='dense')
        strength=np.sqrt((W.reshape(256,2,256,2)**2).sum((1,3)))
        pred=strength>.35
        hit=(pred&truth).sum()
        q=(x[-1].ravel()@W).reshape(256,2)[inv].reshape(16,16,2)
        out.append([seed,name,hit/max(1,pred.sum()),hit/truth.sum(),(pred==truth).all(0)[~both].mean(),(pred==truth).all(0)[both].mean(),loss(q),pred.sum(),truth.sum()])
    return out
if __name__=='__main__':save(mixed,'mixed','seed method precision recall single double error predicted actual')
