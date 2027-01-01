from run import *
def experiment(x,y,mode,breaks):
    w=np.zeros((4,256,256));s=np.zeros((256,256))
    k=0;fatigue=0.;X=[];Y=[];used=np.zeros((256,24),bool)
    def code(a):return np.clip(np.rint(a*127/3),-127,127).astype(np.int8)
    def decode(a):return np.asarray(a)*(3./127)
    for tick in range(len(breaks)):
        n=used.sum(1)
        if breaks[tick]:
            update(w,s,x[k,:,0],x[k,:,1],y[k],(k+n)[:,None])
            X.append(code(x[k]));Y.append(code(y[k]))
            k+=1;fatigue=.6*fatigue+.4
            continue
        fatigue*=.6
        if mode=='quiet' and fatigue>.1:continue
        ids=np.flatnonzero(n<k)
        if not len(ids):continue
        a=decode(X);b=decode(Y)
        R=(a.reshape(k,512)@matrix(w[:,ids],s[ids])).reshape(k,-1,2)-b[:,ids]
        scores=(R**2).sum(2).T
        total=(b[:,ids]**2).sum((0,2))
        keep=scores.sum(1)>.012*(total+1e-8)
        ids=ids[keep]
        if not len(ids):continue
        j=np.where(used[ids,:k],-1,scores[keep]).argmax(1)
        W=w[:,ids];S=s[ids]
        update(W,S,a[j,:,0],a[j,:,1],b[j,ids],(k+n[ids])[:,None])
        used[ids,j]=True;w[:,ids]=W;s[ids]=S
    assert k==24
    return matrix(w,s),used.sum(1)
def trial(seed,condition='base'):
    r=np.random.default_rng(1970000+seed)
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
    for mode in ['adaptive','ordered']:
        W,n,_=replay(train,Y,state,mode,r)
        score(mode,W,n)
    for pattern in ['short','long']:
        clock=([1]*4+[0]*2)*5+[1]*4 if pattern=='short' else [1]*12+[0]*10+[1]*12
        for mode in ['quiet','instant']:
            W,n=experiment(train,Y,mode,clock+[0]*28)
            score(pattern+mode,W,n)
    return out
def pair(seed):return trial(seed)+trial(seed,'bad')
if __name__=='__main__':save(pair,'pause',header)
