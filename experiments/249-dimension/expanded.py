from learner import lap
from common import *
K=16
names=['line','circle','disc','harmonic','two','three']
target=[1,2,2,4,4,6]
intrinsic=[1,1,2,1,2,3]
def world(seed,layout='bands',n=96):
    rng=np.random.default_rng(249000+seed)
    j,i=np.indices((16,16))
    # six bands of wave families. A single observation basis for the whole world.
    label=((j.ravel()-seed)%16)*6//16
    if layout=='random':rng.shuffle(label)
    coord=np.arange(8)*np.pi/4
    sensors=np.linalg.qr(rng.normal(size=(16,16)))[0]
    def sample(count):
        a,b,c=rng.uniform(-np.pi,np.pi,(3,256,count,1))
        amp=rng.uniform(-np.sqrt(3),np.sqrt(3),(256,count,1))
        radius=np.sqrt(2*rng.random((256,count,1)))
        tag=label[:,None,None]
        # u_t = -v_x, v_t = -u_x via characteristics u+v and u-v.
        def at(t):
            right=np.cos(coord-t+a)
            right=np.where(tag==0,amp*np.cos(coord-t)/np.sqrt(2),right)
            right=np.where(tag==2,radius*right,right)
            right+=np.where(tag==3,np.cos(2*(coord-t+a)),0)
            right+=np.where(tag==5,np.cos(2*(coord-t)+c),0)
            left=np.where(tag>=4,np.cos(coord+t+b),0)
            return np.concatenate([right+left,right-left],-1)*.5
        def observe(raw):
            # Unpredictable independent nuisance in mode 3
            noise=rng.normal(0,1.35,(256,count,4))
            basis=np.stack([np.cos(3*coord)/2,np.sin(3*coord)/2])
            nuisance=np.concatenate([noise[:,:,:2]@basis,noise[:,:,2:]@basis],-1)
            return (raw+nuisance)@sensors+rng.normal(0,.025,raw.shape)
        x=at(0);y=at(.83)
        return observe(x),observe(y),x@sensors,y@sensors
    return label,sample(n),sample(1024)
def train(X,Y,mode,seed,steps=180):
    # Coupled reaction-diffusion on 16 hidden directions and 16 measured channels.
    r=np.random.default_rng(250000+seed)
    A=r.normal(0,.03,(1,16,K)).repeat(256,0)
    B=r.normal(0,.03,(1,K,16)).repeat(256,0)
    S=X.transpose(0,2,1)@X/X.shape[1];R=X.transpose(0,2,1)@Y/X.shape[1]
    if mode=='pooled':S=S.mean(0);R=R.mean(0)
    for _ in range(steps):
        err=R-S@(A@B)
        dA=err@B.transpose(0,2,1)-.15*A
        dB=A.transpose(0,2,1)@err-.15*B
        if mode=='field':
            A+=.08*lap(A[None])[0];B+=.08*lap(B[None])[0]
        A+=.17*dA;B+=.17*dB
    assert np.isfinite(A).all()
    return A,B
def rank(s,cut=.95):
    v=s*s
    return 1+(v.cumsum(-1)<cut*v.sum(-1,keepdims=True)).sum(-1)
def score(label,X,Y,Z,W,A,B,name,seed):
    hidden=X@A
    s=np.linalg.svd(hidden,compute_uv=False)
    op=A@B
    # Evaluate clean targets only, never supplied to training.
    preds=X@op
    mse=((preds-W)**2).sum((1,2))
    norm=(W**2).sum((1,2))
    def row(k):
        loc=label==k
        return [seed,name,names[k],target[k],np.sqrt(mse[loc].sum()/norm[loc].sum()),
            np.median(rank(s)[loc]),np.mean(rank(s)[loc]==target[k]),np.mean(rank(s,.90)[loc]==target[k]),np.mean(rank(s,.99)[loc]==target[k]),
            np.mean(rank(np.linalg.svd(op[loc],compute_uv=False))==np.array(target)[label[loc]])]
    return [row(i) for i in range(6)]
def run(seed,layout='bands'):
    label,(x,y,_,_),(X,Y,Z,W)=world(seed,layout)
    rows=[]
    for mode in ['field','local','pooled','ridge','pca']:
        if mode in ['ridge','pca']:
            S=x.transpose(0,2,1)@x/len(x[0]);R=x.transpose(0,2,1)@y/len(y[0])
            ridge=np.linalg.solve(S+.15*np.eye(16),R)
            if mode=='ridge':A=ridge;B=np.broadcast_to(np.eye(16),ridge.shape)
            else:
                A=np.linalg.eigh(S)[1];B=A.transpose(0,2,1)@ridge
        else:A,B=train(x,y,mode,seed)
        if seed==1 and layout=='bands' and mode=='field':np.savez('example.npz',A=A,B=B,label=label,Z=Z,X=X)
        rows.extend(score(label,X,Y,Z,W,A,B,mode,seed))
    return rows
def save_rows(rows,filename):
    with open(filename,'w') as f:
        w=csv.writer(f);w.writerow('seed mode family target error median correct c90 c99 op'.split())
        for vals in rows:w.writerows(vals)
if __name__=='__main__':
    with Pool(3) as pool:save_rows(pool.map(run,range(1,17)),'scores.csv')
