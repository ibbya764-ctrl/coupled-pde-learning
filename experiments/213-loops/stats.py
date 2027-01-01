import numpy as np,csv
def read(f):return list(csv.DictReader(open(f+'.csv')))
def report(f):
 rows=read(f)
 rng=np.random.default_rng(213)
 for k in ['rotation','stretch','rough']:
    print(k,'wave %, map %, conditional loop error ratio, internal rms, gain, count')
    modes=list(dict.fromkeys(a['mode'] for a in rows))
    for mode in modes:
        x=np.array([list(a.values())[3:] for a in rows if a['kind']==k and a['mode']==mode],float)
        assert x.shape==(16,6) and np.isfinite(x).all()
        x[:,:2]*=100
        if mode=='baseline':
            b=x
            old=np.array([float(a['wave']) for a in read('experiment') if a['kind']==k and a['mode']=='residual'])
            assert np.allclose(old*100,b[:,0],atol=1e-8)
        d=b[:,0]-x[:,0]
        ci=np.percentile(d[rng.integers(16,size=(5000,16))].mean(1),[2.5,97.5])
        print(mode,x.mean(0).round(5),sum(d>0),ci.round(4))
if __name__=='__main__':report('loop')
