from summary import *
s=read('coupled_fixed')
assert len(s)==96
for kind in ['flat','curved']:
    a=np.array([[float(v) for v in list(z.values())[3:]] for z in s if z['kind']==kind]).reshape(16,3,8)
    assert np.isfinite(a).all()
    print(kind,'learned shuffle identity privileged',100*a[:,:,:4].mean((0,1)), 'frame err max', a[:,:,4].max(), 'det min',a[:,:,5].min())
    print('by route',100*a[:,:,:4].mean(0))
    print('true loop departure',a[:,:,6].mean())
from verify_paired import evaluate
evaluate(1)
