from run import *
def revisit(X,Y,state):
    w,s=[t.copy() for t in state]
    n=len(X);ids=np.arange(256);counts=np.zeros(256,int)
    unused=np.ones((256,n),bool)
    for j in range(n):
        W=w[:,ids];S=s[ids]
        diff=(X.reshape(n,512)@matrix(W,S)).reshape(n,-1,2)-Y[:,ids]
        loss=(diff**2).sum(2).T
        keep=loss.sum(1)>.012*((Y[:,ids]**2).sum((0,2))+1e-8)
        ids=ids[keep]
        if not len(ids):break
        W=W[:,keep];S=S[keep]
        idx=np.where(unused[ids],loss[keep],-1).argmax(1)
        unused[ids,idx]=False
        update(W,S,X[idx,:,0],X[idx,:,1],Y[idx,ids],24+j)
        w[:,ids]=W;s[ids]=S;counts[ids]+=1
    return matrix(w,s),counts
def quantized(a,bits):
    top=2**(bits-1)-1
    return np.clip(np.rint(a*top/3),-top,top)*3/top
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
        out.append([seed,condition,name,rel(np.stack([u,v]),np.stack([U,V])),(pred==truth).all(0)[both].mean(),n.mean(),n[~both].mean(),n[both].mean(),(n==0).mean(),(n==24).mean()])
    score('none',matrix(*state),np.zeros(256))
    R=np.random.default_rng(seed+1960000)
    q=np.linalg.qr(R.normal(size=(24,24)))[0]
    order=R.permutation(24)
    for n in [6,12,24]:
        if n<24:
            score('subset%d'%n,*revisit(train[order[:n]],Y[order[:n]],state))
        def mix(t):return (q[:n]@t.reshape(24,-1)).reshape(n,256,2)
        score('mix%d'%n,*revisit(mix(train),mix(Y),state))
    for bits in [4,8]:
        score('quant%d'%bits,*revisit(quantized(train,bits),quantized(Y,bits),state))
    score('exact',*revisit(train,Y,state))
    # Frozen first-pass teacher synthesizes paired latent memories.
    X=R.normal(size=train.shape)
    Z=(X.reshape(24,-1)@matrix(*state)).reshape(Y.shape)
    score('self',*revisit(X,Z,state))
    w,s=[v.copy() for v in state]
    for k,(a,b) in enumerate(zip(X,Z)):update(w,s,a[:,0],a[:,1],b,24+k)
    score('forced_self',matrix(w,s),np.full(256,24))
    return out
if __name__=='__main__':save(trial,'memory',header)
