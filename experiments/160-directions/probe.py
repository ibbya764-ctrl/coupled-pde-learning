from learn import *
with open('decode.csv','w') as f:
    out=csv.writer(f);out.writerow(['seed','rank','speed_R2','drift_R2'])
    for i in range(1,17):
        m=np.load('model%d.npz'%i)
        w,B=m['w'],m['B']
        r=np.random.default_rng(7100000+i)
        c=r.uniform(.65,1.35,(32,16));d=r.uniform(-.25,.25,c.shape)
        x,y,*_=sample(r,c,d)
        z=infer(x,y,w,B,8).mean(2).reshape(-1,len(B))
        z=np.column_stack([z,np.ones(len(z))])
        target=np.stack([c,d],-1).reshape(-1,2)
        fit=np.linalg.lstsq(z[:256],target[:256],rcond=None)[0]
        pred=z[256:]@fit
        test=target[256:]
        score=1-((pred-test)**2).mean(0)/test.var(0)
        out.writerow([i,len(B),*score])
a=np.loadtxt('decode.csv',delimiter=',',skiprows=1)[:,2:]
print('mean, min R2',a.mean(0),a.min(0))
