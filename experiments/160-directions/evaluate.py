from learn import *
def run(seed):
    snaps,h=train(seed)
    r=np.random.default_rng(6100000+seed)
    w,B=snaps[-1]
    np.savez('model%d.npz'%seed,w=w,B=B,w0=snaps[0][0],B0=snaps[0][1])
    rows=[]
    for name in ['speed','both','outside','noisy']:
        c=r.uniform(.65,1.35,(16,16));d=r.uniform(-.25,.25,c.shape)
        if name=='speed':d*=0
        if name=='outside':c=r.choice([.45,1.55],c.shape);d=r.choice([-.4,.4],c.shape)
        x,y,a,b,U,V=sample(r,c,d,.02 if name=='noisy' else .003)
        for method in ['early','local','diffuse','pooled','ridge','ls','first']:
            m,T=snaps[0] if method=='early' else (w,B)
            if method=='first':T=T[:1]
            if method in ('ridge','ls'):
                D=x if method=='ridge' else x@T.T
                R=y if method=='ridge' else y-x@m
                J=D.swapaxes(-1,-2)
                z=np.linalg.solve((J@D).sum(2)+np.eye(D.shape[-1])*(.01 if method=='ridge' else 1e-7),(J@R[...,None]).sum(2))[...,0]
                W=(z if method=='ridge' else m+z@T)[:,:,None,:]
            else:
                z=infer(x,y,m,T,{'local':0,'pooled':-1}.get(method,8))
                W=m+z@T
            u,v=forecast(a,b,W)
            err=np.sqrt(((u-U)**2+(v-V)**2).sum((1,2))/(U**2+V**2).sum((1,2)))
            rows.append([seed,name,method,err.mean(),err.max()])
    return h,rows
if __name__=='__main__':
    with Pool(4) as pool:out=pool.map(run,range(1,17))
    for i,(path,header) in enumerate([('growth','seed stage step rank mse'),('errors','seed test method mean worst')]):
        with open(path+'.csv','w') as f:
            writer=csv.writer(f);writer.writerow(header.split())
            for res in out:writer.writerows(res[i])
