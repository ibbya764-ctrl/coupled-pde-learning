from paths import *
def transform(m,r,s):
    p=np.rot90(ids,r)
    if s:p=p[4:12,4:12].repeat(2,0).repeat(2,1)
    A=np.eye(256,dtype=bool)
    for j,b in zip([-1,-2],m):
        q=np.roll(ids,-1,j)
        A[ids,q]=A[q,ids]=b
    return np.stack([A[p,np.roll(p,-1,j)] for j in [-1,-2]])
def candidates(m):
    offsets=np.indices((16,16)).reshape(2,-1).T
    base=np.array([transform(m,r,s) for s in range(2) for r in range(4)])
    i=(ids//16-offsets[:,0,None,None])%16
    j=(ids%16-offsets[:,1,None,None])%16
    return base[:,:,i,j].transpose(0,2,1,3,4).reshape(-1,512)
def test(seed):
    rng=np.random.default_rng(1910000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    bank=[fit(simulate(rng,P,Q,12,k)[0])[k] for k in (0,1)]
    k=rng.integers(0,3,64)[tr].reshape(16,16)*.5
    def read(t):
        g,u=simulate(rng,P,Q,8,t)
        loss,c=mixed(g[:,:4],bank);return g[:,:4],u[:,15],(loss[0]-loss[1]+c)/2,c
    _,_,n,c=read(k);m=paths(ratio(n.sum(0),c.sum(0)))
    C=candidates(m);B=(1.-C);B-=B.mean(1,keepdims=True);B/=np.linalg.norm(B,axis=1,keepdims=True)+1e-12
    rows=[]
    for case,r,s in [('rotate',2,0),('zoom',1,1),('tilt',0,0),('resize',0,0),('novel',0,0)]:
        i,j=rng.integers(0,16,2);p=np.rot90(k,r)
        if s:p=p[4:12,4:12].repeat(2,0).repeat(2,1)
        target=1-np.roll(p,(i,j),(0,1))
        if case in ['tilt','resize']:
            a=.47 if case=='tilt' else 0
            scale=1.5 if case=='resize' else 1
            Y,X=(np.indices((16,16))-7.5)/scale
            iy=np.rint(7.5+Y*np.cos(a)-X*np.sin(a)).astype(int)%16
            ix=np.rint(7.5+X*np.cos(a)+Y*np.sin(a)).astype(int)%16
            target=1-np.roll(k[iy,ix],(i,j),(0,1))
        if case=='novel':target=rng.integers(0,3,size=(8,8)).repeat(2,0).repeat(2,1)*.5
        g,u,n,c=read(target);raw=ratio(n,c)
        d=np.stack([abs(delta(raw,jj)) for jj in [-1,-2]])
        score=B@d.transpose(1,0,2,3).reshape(8,-1).T
        top=score.argmax(0);aligned=C[top].reshape(8,2,16,16).transpose(1,0,2,3)
        idx=(4*s+r)*256+i*16+j
        gold=C[idx].reshape(2,16,16)
        if case!='novel':assert np.all(gold==np.roll(transform(m,r,s),(i,j),(-2,-1)))
        D=d.transpose(1,0,2,3).reshape(8,-1)
        conf=score.max(0)/np.linalg.norm(D-D.mean(1,keepdims=True),axis=1)
        accept=conf>.5
        for method,mask in dict(current=d<.55,aligned=aligned,veto=aligned&(d<.55),select=np.where(accept[None,:,None,None],aligned,d<.55)).items():
            if method=='supplied' and case=='novel':continue
            z=spread(n,c,mask)
            rows.append([seed,case,method,err(mixed(g,bank,z),u),accept.mean(),conf.mean()])
    return rows
def write(name,header,fn):
    with Pool(5) as pool:res=pool.map(fn,range(32))
    with open(name+'.csv','w') as f:
        w=csv.writer(f);w.writerow(header.split())
        for rows in res:w.writerows(rows)
if __name__=='__main__':write('outside','seed case method error accept confidence',test)
