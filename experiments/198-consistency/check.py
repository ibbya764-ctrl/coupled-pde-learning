from audit import *
from experiment import grad,square
r=np.random.default_rng(111)
W=r.normal(size=(2,16,16,2,2));D=r.normal(size=W.shape)
loss=lambda Z:.5*(square(Z)**2).sum()
num=(loss(W+1e-5*D)-loss(W-1e-5*D))/2e-5
np.testing.assert_allclose(num,(grad(W)*D).sum(),rtol=1e-6)
s=read('repair');assert len(s)==1440
for case in ['scatter','block']:
 for kind in ['flat','curved','rough']:
    x={}
    for mode in ['empty','equal','plain','aligned','complete']:
        q=np.array([[float(z[f]) for f in ['error','edge','gauge']] for z in s if z['case']==case and z['kind']==kind and z['method']==mode]).reshape(16,3,3)
        assert np.isfinite(q).all() and q[:,:,2].max()<1e-10
        x[mode]=q[:,:,:2].mean(1)*100
    diff=x['equal']-x['aligned']
    print(case,kind,'wave,edge', {k:np.round(v.mean(0),3).tolist() for k,v in x.items()})
    print('equal minus aligned 95%',np.percentile(diff[r.integers(16,size=(5000,16))].mean(1),[2.5,97.5],axis=0).round(3))
print('largest frame error',max(float(z['gauge']) for z in s))
