import csv,numpy as np
def array(f):
    a=list(csv.DictReader(open(f+'_fixed.csv')))
    return np.array([[float(v) for v in list(z.values())[3:]] for z in a]).reshape(16,2,3,8)
a=array('scaled');b=array('coupled')
assert np.isfinite(a).all() and np.isfinite(b).all()
np.testing.assert_allclose(a[:,:,:,2:4],b[:,:,:,2:4])
assert a[:,:,:,3].max()<.15 and a[:,:,:,5].min()>0
assert a[:,:,:,4].max()<1e-12
r=np.random.default_rng(193)
for label,control in [('fixed rate',b[:,:,:,0]),('shuffled',a[:,:,:,1]),('privileged',a[:,:,:,3])]:
    d=100*(control-a[:,:,:,0]).mean((1,2))
    print(label,'minus normalized, points',d.mean(),np.percentile(r.choice(d,(5000,16)).mean(1),[2.5,97.5]))
