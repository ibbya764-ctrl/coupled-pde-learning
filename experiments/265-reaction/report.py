from readout import *
for name,start in [('test',401),('transfer',501)]:
    R=list(csv.DictReader(open(name+'.csv')))
    data={}
    for (k,m,D,g),v in read(name).items():
        assert v.shape==(8,9,4) and np.isfinite(v).all()
        rows=[r for r in R if r['kind']==k and r['mode']==m]
        assert [int(r['seed']) for r in rows]==np.repeat(np.arange(start,start+8),18).tolist()
        data[k,m]=v
        print(k,m,'step 0 4 8 16 32 80',np.round(100*v.mean(0)[[0,1,2,3,5,8],0],2),'final alignment %.4f min %.4f'%(v[:,-1,1].mean(),v[:,-1,1].min()),'max err %.2f'%(100*v[:,-1,0].max()))
    for k in sorted(set(k for k,m in data)):
        if name=='test':
            if (k,'zero') in data:assert np.allclose(data[k,'zero'],data[k,'fixed'])
            a,b='localwide','signed'
        else:
            a,b='freeze','scramble'
            assert np.array_equal(data[k,a][:,0,0],data[k,b][:,0,0])
            assert np.all(data[k,a][:,0,2]==0)
            assert np.all(data[k,a][:,:,3]==data[k,a][:,:1,3])
        delta=100*(data[k,b][:,-1,0]-data[k,a][:,-1,0])
        low,high=np.percentile(delta[np.random.default_rng(265).integers(8,size=(10000,8))].mean(1),[2.5,97.5])
        print(k,b,'minus',a,np.round([delta.mean(),low,high],2),'wins',sum(delta>0))
