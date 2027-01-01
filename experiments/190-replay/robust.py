from run import *
import time
def flexible(x,y,state,mode):
    w,s=[v.copy() for v in state];X=x.reshape(24,512)
    b=y.transpose(1,0,2);total=np.zeros(256,int)
    if mode=='ordered':
        for k,(a,t) in enumerate(zip(x,y)):update(w,s,a[:,0],a[:,1],t,24+k)
        return matrix(w,s),total+24
    left=np.ones((256,24),bool);ids=np.arange(256)
    period=4 if mode=='chunk' else 1
    for k in range(0,24,period):
        W=w[:,ids];S=s[ids]
        scores=(((X@matrix(W,S)).reshape(24,-1,2).transpose(1,0,2)-b[ids])**2).sum(2)
        power=(b[ids]**2).sum((1,2))
        test=scores.sum(1) if mode=='adaptive' else np.partition(scores,21,axis=1)[:,:22].sum(1)
        keep=test>.012*(power+1e-8)
        ids=ids[keep];W=W[:,keep];S=S[keep];scores=scores[keep]
        if not len(ids):break
        rank=scores.copy()
        if mode=='defer':
            med=np.median(scores,axis=1)
            rank[scores>25*med[:,None]]=0
        order=np.argsort(np.where(left[ids],rank,-1),axis=1)[:,::-1]
        for j in range(period):
            choice=order[:,j];left[ids,choice]=False
            update(W,S,x[choice,:,0],x[choice,:,1],b[ids,choice],24+k+j)
        w[:,ids]=W;s[ids]=S;total[ids]+=period
    return matrix(w,s),total
def trial(seed,condition):
    r=np.random.default_rng(1950000+seed)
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
    for name in np.random.default_rng(seed).permutation(['adaptive','trim','defer','chunk','ordered']):
        start=time.process_time()
        M,n=flexible(train,Y,state,name)
        elapsed=time.process_time()-start
        pred=np.sqrt((M.reshape(256,2,256,2)**2).sum((1,3)))>.35
        q=(x[-1].ravel()@M).reshape(256,2)[inv].reshape(16,16,2)
        u,v=rollout(A[1],H[1],m['w']+((q+data['origin'])@m['B'])[:,:,None,:])
        out.append([seed,condition,name,rel(np.stack([u,v]),np.stack([U,V])),(pred==truth).all(0)[both].mean(),n.mean(),(n==24).mean(),elapsed])
    return out
def both_trials(seed):return trial(seed,'clean')+trial(seed,'bad')
if __name__=='__main__':save(both_trials,'robust','seed condition method error double count capped cpu')
