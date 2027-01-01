from shapes import *
def ratio(A):
    n=A.sum(1)**-.5
    v=np.linalg.eigvalsh(np.eye(len(A))-n[:,None]*A*n[None,:])
    return v[2]/max(1e-12,v[1])
def links(p):
    centers=[p[0]]
    D=np.full(len(p),np.inf)
    for i in range(39):
        D=np.minimum(D,np.linalg.norm(p-centers[-1],axis=1))
        centers.append(p[np.argmax(D)])
    d=cdist(p,centers)
    s=np.median(np.sort(cdist(centers,centers),axis=1)[:,1])
    return d,s
def test(seed):
    r=np.random.default_rng(1720000+seed)
    m=np.load('model%d.npz'%seed);w,B=m['w'],m['B']
    rows=[]
    for noise in [.003,.035]:
        for gap in [0,.02]:
            phase=r.uniform(-np.pi,np.pi)
            t=np.tile(phase+np.arange(64)*2*np.pi*(1-gap)/64,8).reshape(32,16)
            x,y,*_=sample(r,1+.33*np.cos(t),.23*np.sin(t),noise)
            p=infer(x,y,w,B,8).mean(2).reshape(-1,2)
            d,s=links(p)
            static=structure(p)[1]
            for width in [.25,.5,1.]:
                q=np.exp(-.5*(d/(width*s))**2)
                q/=q.sum(1,keepdims=True)
                for kind in ['loop','reflect','shuffle']:
                    order=np.arange(len(p)).reshape(8,64)
                    if kind=='reflect':order[1::2]=order[1::2,::-1].copy()
                    if kind=='shuffle':r.shuffle(order.reshape(-1))
                    a=q[order.reshape(-1)]
                    W=a[:-1].T@a[1:]
                    val=ratio(W+W.T)
                    rows.append([seed,noise,gap,width,kind,static,val])
                    if seed==1 and noise==.003 and gap==.02 and width==.5 and kind!='shuffle':
                        np.savez(kind+'.npz',nodes=(q.T@p)/q.sum(0)[:,None],edges=W+W.T,points=p)
    return rows
if __name__=='__main__':
    with Pool(3) as pool:out=pool.map(test,range(1,17))
    with open('links.csv','w') as f:
        writer=csv.writer(f);writer.writerow('seed noise gap width kind static temporal'.split())
        for rows in out:writer.writerows(rows)
