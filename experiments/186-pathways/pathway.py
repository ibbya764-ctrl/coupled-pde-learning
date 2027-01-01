from discover import *
from connection import step
from scipy.special import expit
def fit(x,y,mode,trace=None):
    W=np.zeros((256,256,2,2));S=np.zeros((256,256));K=expit(.7*(S-8))
    if mode in ['replay','independent2']:
        x=np.concatenate([x,x]);y=np.concatenate([y,y])
    for k,(a,b) in enumerate(zip(x/.105,y/.105)):
        u,v=a.T
        p=W[...,0,0]*u+W[...,0,1]*v
        q=W[...,1,0]*u+W[...,1,1]*v
        g=K/np.maximum(1,K.sum(1,keepdims=True)/2)
        e=b[:,0,None];f=b[:,1,None]
        if mode not in ['independent','independent2']:
            e=e-(g*p).sum(1,keepdims=True)+g*p
            f=f-(g*q).sum(1,keepdims=True)+g*q
        gain=p*(2*e-p)+q*(2*f-q)
        if mode in ['diffuse','protected']:
            lap=0
            for axis in (0,1):
                d=np.roll(S,-1,axis)-S
                if mode=='protected':d=d/(1+(d/3)**2)
                lap=lap+d-np.roll(d,1,axis)
            S+=.06*lap
        S+=gain
        K=expit(.7*(S-8))
        rate=min(.55,3/(k+1))/(.12+u*u+v*v)
        W[...,0,0]+=(e-p)*(rate*u)
        W[...,0,1]+=(e-p)*(rate*v)
        W[...,1,0]+=(f-q)*(rate*u)
        W[...,1,1]+=(f-q)*(rate*v)
        if trace is not None:trace.append(K.copy())
    return (W*K[...,None,None]).transpose(1,3,0,2).reshape(512,512)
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
    for name in ['independent','feedback','diffuse','protected','replay','independent2','shuffle']:
        W=fit(x[:-1],Y if name!='shuffle' else r.permutation(Y),name)
        strength=np.sqrt((W.reshape(256,2,256,2)**2).sum((1,3)))
        pred=strength>.35
        hit=(pred&truth).sum()
        q=(x[-1].ravel()@W).reshape(256,2)[inv].reshape(16,16,2)
        out.append([seed,name,hit/max(1,pred.sum()),hit/truth.sum(),(pred==truth).all(0)[~both].mean(),(pred==truth).all(0)[both].mean(),loss(q),pred.sum(),truth.sum()])
    return out
if __name__=='__main__':save(mixed,'pathways','seed method precision recall single double error predicted actual')
