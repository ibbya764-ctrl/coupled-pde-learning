import numpy as np,csv
from multiprocessing import Pool
def pair(x,y):
    return np.sqrt(np.maximum(0,(x*x).sum(1)[:,None]+(y*y).sum(1)[None,:]-2*x@y.T))
def intrinsic(x,y,rng,k=16):
    # Propose axes from one half of local examples, score the held-out energy they explain.
    ids=rng.choice(len(x),48,replace=False)
    near=np.argsort(pair(x[ids],x),axis=1)[:,1:k+1]
    a=x[near[:,::2]];b=y[near[:,1::2]]
    a=a-a.mean(1,keepdims=True);b=b-b.mean(1,keepdims=True)
    base=(b*b).sum((1,2))
    count=np.zeros(len(ids))
    for _ in range(6):
        v=rng.normal(size=(len(ids),12))
        for j in range(25):
            v=np.einsum('ijk,ij->ik',a,(a*v[:,None]).sum(2))
            v/=np.linalg.norm(v,axis=1,keepdims=True)+1e-20
        p=(b*v[:,None]).sum(2)
        count+=((p*p).sum(1)>.10*base)
        a-=((a*v[:,None]).sum(2)[:,:,None]*v[:,None])
        b-=p[:,:,None]*v[:,None]
    return np.median(count),np.mean(count)
def test(seed):
    rng=np.random.default_rng(4520000+seed);rows=[]
    for case in ['ring','two','warped','sphere','noisy','unrelated']:
        n=256
        z=rng.permutation(n)
        if case=='ring':base=np.stack([np.cos(z*np.pi/128),np.sin(z*np.pi/128)],1)
        elif case=='sphere':
            base=rng.normal(size=(n,3));base/=np.linalg.norm(base,axis=1)[:,None]
        else:
            phase=np.stack([z%16,z//16],1)*np.pi/8
            base=np.c_[np.cos(phase),np.sin(phase)]
        A=np.linalg.qr(rng.normal(size=(12,12)))[0][:len(base[0])]
        B=np.linalg.qr(rng.normal(size=(12,12)))[0][:len(base[0])]
        clean=base@A;target=base@B
        if case=='warped':target+=.6*(target**2)
        if case=='unrelated':target=target[rng.permutation(n)]
        sigma=.06 if case=='noisy' else .005
        x,x2=[clean+rng.normal(0,sigma,clean.shape) for _ in range(2)]
        y=target+rng.normal(0,sigma,target.shape)
        rank,mean=intrinsic(x,x2,rng)
        order=rng.permutation(n);y=y[order];inv=np.argsort(order)
        idx=rng.permutation(n)
        for k in [2,4,8,16]:
            anchors=idx[:k];q=idx[k:];candidates=np.sort(inv[q])
            dx=pair(x[q],x[anchors]);dy=pair(y[candidates],y[inv[anchors]])
            for method,D in [('coordinates',pair(x[q],y[candidates])),('relations',pair(dx,dy)),('scramble',pair(dx,dy[:,::-1]))]:
                pred=order[candidates[D.argmin(1)]]
                rows.append([seed,case,k,method,(pred==q).mean(),rank,mean,np.linalg.norm(base[pred]-base[q],axis=1).mean()])
    return rows
if __name__=='__main__':
    with Pool(5) as pool:res=pool.map(test,range(32))
    with open('relations.csv','w') as f:
        w=csv.writer(f);w.writerow('seed case anchors method accuracy median_dim mean_dim distance'.split())
        for a in res:w.writerows(a)
