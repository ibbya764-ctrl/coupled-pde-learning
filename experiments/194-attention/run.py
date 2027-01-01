from pathway import *
def initialise(x,y):
    w=np.zeros((4,256,256));s=np.zeros((256,256))
    for k in range(24):update(w,s,x[k,:,0],x[k,:,1],y[k],k)
    return w,s
def update(w,s,u,v,b,k):
    p=w[0]*u+w[1]*v;q=w[2]*u+w[3]*v
    g=expit(.7*(s-8));g/=np.maximum(1,g.sum(1,keepdims=True)/2)
    e=b[:,0,None]-(g*p).sum(1,keepdims=True)+g*p
    f=b[:,1,None]-(g*q).sum(1,keepdims=True)+g*q
    s+=p*(2*e-p)+q*(2*f-q)
    rate=np.minimum(.55,3/(k+1))/(.12+u*u+v*v)
    w[0]+=(e-p)*(rate*u);w[1]+=(e-p)*(rate*v)
    w[2]+=(f-q)*(rate*u);w[3]+=(f-q)*(rate*v)
def matrix(w,s):
    return (w*expit(.7*(s-8))).reshape(2,2,-1,256).transpose(3,1,2,0).reshape(512,-1)
def replay(x,y,state,mode,r,counts=None):
    w,s=[v.copy() for v in state]
    X=x.reshape(24,512)
    b=y.transpose(1,0,2)
    risk=np.sum((X@matrix(w,s)-y.reshape(24,512))**2,axis=0).reshape(-1,2).sum(1)/(1e-8+(b*b).sum((1,2)))
    if counts is None:counts=np.full(256,24)
    left=np.ones((256,24),bool)
    order=np.argsort(r.random((256,24)),axis=1)
    total=np.zeros(256,int)
    for k in range(24):
        ids=np.where(counts>k)[0]
        if not len(ids):break
        W=w[:,ids];S=s[ids]
        if mode in ['priority','adaptive']:
            err=(X@matrix(W,S)).reshape(24,-1,2).transpose(1,0,2)-b[ids]
            scores=(err*err).sum(2)
            if mode!='priority':
                keep=scores.sum(1)>.012*((b[ids]**2).sum((1,2))+1e-8)
                counts[ids[~keep]]=k
                ids=ids[keep];W=W[:,keep];S=S[keep];scores=scores[keep]
                if not len(ids):break
            choice=np.argmax(np.where(left[ids],scores,-1),axis=1)
            left[ids,choice]=False
        elif mode=='ordered':choice=np.full(len(ids),k)
        else:choice=order[ids,k]
        update(W,S,x[choice,:,0],x[choice,:,1],b[ids,choice],24+k)
        w[:,ids]=W;s[ids]=S;total[ids]+=1
    return matrix(w,s),total,risk
def run(seed,condition='base'):
    r=np.random.default_rng(1850000+seed)
    data,x,y,T,perm,inv=setup(seed)
    m=np.load('model%d.npz'%seed)
    both=r.random(256)<.5
    ix=r.integers(2,size=256)
    co=np.eye(2)[ix].T.copy();co[:,both]=1/np.sqrt(2)
    truth=np.zeros((256,256),bool)
    for j in range(2):truth[T[j],np.arange(256)]=co[j]>0
    goal=np.stack([step(data['M'],data['X'][-1],d).reshape(256,2)[perm] for d in [0,1]])
    target=(goal*co[...,None]).sum(0)[inv].reshape(16,16,2)
    _,_,A,H,U,V=sample(r,1+target[...,0],target[...,1],0.)
    Y=(y*co[None,:,:,None]).sum(1)/.105
    if condition=='bad':
        for j in range(256):
            t=r.integers(24);Y[t,j]=Y[t,(j+1)%256]
    train=x[:-1]/.105
    state=initialise(train,Y)
    out=[]
    def score(name,W,n):
        u,v=rollout(A[1],H[1],m['w']+((((x[-1].ravel()@W).reshape(256,2)[inv].reshape(16,16,2)+data['origin'])@m['B'])[:,:,None,:]))
        pred=np.sqrt((W.reshape(256,2,256,2)**2).sum((1,3)))>.35
        out.append([seed,condition,name,rel(np.stack([u,v]),np.stack([U,V])),(pred==truth).all(0)[both].mean(),n.mean(),n[~both].mean(),n[both].mean(),(n==0).mean(),(n==24).mean()])
    score('none',matrix(*state),np.zeros(256))
    for name in ['adaptive','matched','spread','ordered','random','priority']:
        counts=None
        if name=='matched':counts=budget.copy()
        if name=='spread':
            counts=np.full(256,budget.sum()//256);counts[r.permutation(256)[:budget.sum()%256]]+=1
        W,n,risk=replay(train,Y,state,name,r,counts)
        if name=='adaptive':budget=n.copy()
        if name in ['matched','spread']:assert n.sum()==budget.sum()
        score(name,W,n)
    return out
header='seed condition method error double count single_cost double_cost skipped capped'
if __name__=='__main__':save(run,'clean',header)
