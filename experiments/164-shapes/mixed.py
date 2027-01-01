from shapes import *
def extra(r,c,d,noise=.003):
    t=np.array([-dt,0,dt,2*dt,14*dt])[:,None,None,None,None]
    k=np.arange(1,5)[None,None,None,:,None]*np.pi/8
    p=r.uniform(0,2*np.pi,(2,*c.shape,4,1))
    def wave(s):return np.cos(k*(np.arange(16)-s[...,None,None]*t)+p.pop()).sum(-2)/2
    p=list(p)
    l=wave(d+c);h=wave(d-c)
    U,V=l+h,l-h
    a,b=[u[:4]+r.normal(0,noise,u[:4].shape) for u in [U,V]]
    X=np.stack([inputs(a[1],b[1]),inputs(b[1],a[1])],-2)
    Y=np.stack([(a[2]-a[0])/(2*dt),(b[2]-b[0])/(2*dt)],-1)
    return X,Y,a,b,U[-1],V[-1]
def test(seed):
    r=np.random.default_rng(950000+seed);rows=[]
    m=np.load('model%d.npz'%seed);w,B=m['w'],m['B']
    for k in ['loop','curve','arc']:
        x,y,*_=sample(r,*world(r,k,24))
        p=infer(x,y,w,B,8).mean(2).reshape(-1,2)
        for cond in ['stay','leave','mixed']:
            c,d=world(r,k if cond!="leave" else "disk",24)
            if cond=="mixed":
                u,v=world(r,"disk",24);mask=r.random(c.shape)<.5
                c[mask]=u[mask];d[mask]=v[mask]
            x,y,a,b,U,V=extra(r,c,d,.035)
            z=infer(x,y,w,B,-1)
            pr=tangent(p,z.reshape(-1,2))[0].reshape(z.shape)
            costs=[];loss=[]
            for q in [z,pr]:
                W=w+q@B
                u=a[1]+2*dt*predict_rate(a[2],b[2],W)
                v=b[1]+2*dt*predict_rate(b[2],a[2],W)
                costs.append(((u-a[3])**2+(v-b[3])**2).mean(2))
                u,v=forecast(a[1:],b[1:],W)
                loss.append(np.sqrt(((u-U)**2+(v-V)**2).sum((1,2))/(U**2+V**2).sum((1,2))))
            mask=costs[1]<costs[0]
            global_mask=costs[1].mean(1)<costs[0].mean(1)
            W=w+np.where(mask[...,None,None],pr,z)@B
            u,v=forecast(a[1:],b[1:],W)
            local=np.sqrt(((u-U)**2+(v-V)**2).sum((1,2))/(U**2+V**2).sum((1,2)))
            rows.append([seed,k,cond,loss[0].mean(),loss[1].mean(),np.where(global_mask,loss[1],loss[0]).mean(),local.mean(),mask.mean()])
    return rows
if __name__=='__main__':
    with Pool(3) as pool:out=pool.map(test,range(1,17))
    with open('mixed.csv','w') as f:
        writer=csv.writer(f);writer.writerow('seed kind condition pooled project global local fraction'.split())
        for rows in out:writer.writerows(rows)
