from discover import *
from connection import step
def fit(x,y,sparse):
    # Link state is a 2x2 map plus a scalar trace of predictive advantage.
    x=x/.105;y=y/.105
    W=np.zeros((256,256,2,2));score=np.zeros((256,256))
    for k,(a,b) in enumerate(zip(x,y)):
        pred=np.einsum('ijab,jb->ija',W,a)
        improvement=(pred*(2*b[:,None,:]-pred)).sum(2)
        score+=improvement
        residual=b[:,None,:]-pred
        W+=residual[:,:,:,None]*(a*(min(.55,3/(k+1))/(.12+(a*a).sum(1)))[:,None])[None,:,None,:]
    gate=1/(1+np.exp(-.7*(score-8))) if sparse else np.ones_like(score)
    return (W*gate[...,None,None]).transpose(1,3,0,2).reshape(512,512)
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
    for name in ['online']:
        W=fit(x[:-1],Y if name!='shuffle' else r.permutation(Y),name!='dense')
        strength=np.sqrt((W.reshape(256,2,256,2)**2).sum((1,3)))
        pred=strength>.35
        hit=(pred&truth).sum()
        q=(x[-1].ravel()@W).reshape(256,2)[inv].reshape(16,16,2)
        out.append([seed,name,hit/max(1,pred.sum()),hit/truth.sum(),(pred==truth).all(0)[~both].mean(),(pred==truth).all(0)[both].mean(),loss(q),pred.sum(),truth.sum()])
    return out
if __name__=='__main__':save(mixed,'online','seed method precision recall single double error predicted actual')
