from run import *
def stream(x,y,mode,r,schedule=None):
    w=np.zeros((4,256,256));s=np.zeros((256,256));used=np.zeros((256,24),bool)
    slow=np.ones(256);att=np.zeros(256);history=[]
    for k in range(24):
        a=x[k]
        count=used.sum(1)
        update(w,s,a[:,0],a[:,1],y[k],(k+count)[:,None])
        # Only observations strictly earlier than this arrival are eligible.
        if not k:continue
        e=(x[:k].reshape(k,512)@matrix(w,s)-y[:k].reshape(k,512)).reshape(k,256,2)
        scores=(e*e).sum(2).T
        risk=scores.sum(1)/((y[:k]**2).sum((0,2))+1e-8)
        progress=np.maximum(0,slow-risk)
        slow+=.25*(np.minimum(1,risk)-slow)
        att=.45*att+.55*progress
        take=(risk>.012)&(att>.04)
        if mode=='error':take=risk>.012
        if mode=='budget':
            n=schedule[k-1].sum()
            take=np.zeros(256,bool)
            take[np.argsort(-risk)[:n]]=True
        if mode=='random':take=schedule[k-1]
        history.append(take)
        ids=np.where(take)[0]
        if not len(ids):continue
        if mode=='random':scores=r.random(scores.shape)
        idx=np.where(used[ids,:k],-1,scores[ids]).argmax(1)
        W=w[:,ids];S=s[ids]
        update(W,S,x[idx,:,0],x[idx,:,1],y[idx,ids],(k+1+count[ids])[:,None])
        w[:,ids]=W;s[ids]=S;used[ids,idx]=True
    return matrix(w,s),used.sum(1),np.array(history)
def trial(seed,condition='base'):
    r=np.random.default_rng(1940000+seed)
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
        out.append([seed,condition,name,rel(np.stack([u,v]),np.stack([U,V])),(pred==truth).all(0)[both].mean(),n.mean(),n[~both].mean(),n[both].mean(),(n==0).mean(),(n>=23).mean()])
    score('none',matrix(*state),np.zeros(256))
    for name in ['adaptive','ordered']:
        W,n,_=replay(train,Y,state,name,r)
        score(name,W,n)
    for name in ['progress','random','budget','error']:
        W,n,h=stream(train,Y,name,r,None if name=='progress' else schedule)
        if name=='progress':schedule=h
        if name in ['budget','random']:assert np.array_equal(h.sum(1),schedule.sum(1))
        score(name,W,n)
    return out
def pair(seed):return trial(seed)+trial(seed,'bad')
if __name__=='__main__':save(pair,'stream',header)
