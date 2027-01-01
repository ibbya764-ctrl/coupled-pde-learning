from inputs4 import *
def confidence(costs,mode):
    e,f=costs
    if mode=='hard':return (e>f).astype(float)
    if mode=='global':return (e.mean(1,keepdims=True)>f.mean(1,keepdims=True)).astype(float)
    if mode=='direct':return e*0
    if mode=='memory':return e*0+1
    drive=(e-f)/(.00001+e+f)
    C=np.full_like(e,.5)
    g=np.ones_like(e)*.15
    if mode=='reaction':g*=0
    if mode=='adaptive':g/=1+((drive-np.roll(drive,-1,1))/.15)**2
    for _ in range(16):
        flux=g*(np.roll(C,-1,1)-C)
        C+=flux-np.roll(flux,1,1)
        C=1/(1+(1-C)/C*np.exp(-2*drive))
    assert np.all((C>=0)&(C<=1))
    return C
def test(seed):
    r=np.random.default_rng(1690000+seed);rows=[]
    m=np.load('model%d.npz'%seed);w,B=m['w'],m['B']
    for k in ['loop','curve','arc']:
        x,y,*_=sample(r,*world(r,k,24))
        p=infer(x,y,w,B,8).mean(2).reshape(-1,2)
        for cond in ['stay','leave','mixed','halves']:
            c,d=world(r,k if cond!="leave" else "disk",24)
            if cond in ['mixed','halves']:
                u,v=world(r,"disk",24)
                mask=r.random(c.shape)<.5 if cond=='mixed' else (np.arange(16)+r.integers(16,size=(24,1)))%16<8
                c[mask]=u[mask];d[mask]=v[mask]
            x,y,a,b,U,V=extra(r,c,d,.035)
            z=infer(x,y,w,B,-1)
            pr=tangent(p,z.reshape(-1,2))[0].reshape(z.shape)
            costs=[]
            for q in [z,pr]:
                W=w+q@B
                u=a[1]+2*dt*predict_rate(a[2],b[2],W)
                v=b[1]+2*dt*predict_rate(b[2],a[2],W)
                costs.append(((u-a[3])**2+(v-b[3])**2).mean(2))
            for method in ['global','hard','direct','memory','reaction','diffuse','adaptive']:
                C=confidence(costs,method)
                W=w+(z+C[...,None,None]*(pr-z))@B
                u,v=forecast(a[1:],b[1:],W)
                loss=np.sqrt(((u-U)**2+(v-V)**2).sum((1,2))/(U**2+V**2).sum((1,2)))
                rows.append([seed,k,cond,method,loss.mean(),C.mean()])
    return rows
if __name__=='__main__':
    with Pool(3) as pool:out=pool.map(test,range(1,17))
    with open('fields.csv','w') as f:
        writer=csv.writer(f);writer.writerow('seed kind condition method error confidence'.split())
        for rows in out:writer.writerows(rows)
