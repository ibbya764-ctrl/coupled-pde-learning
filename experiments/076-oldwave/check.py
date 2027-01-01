from experiment import *
def read(f):return np.genfromtxt(f+'.csv',names=True,delimiter=',',dtype=None,encoding=None)
for f,n in [('results',12*(6*7+8)),('shared',168),('forecast',324),('stable',648),('radial',216),('route',216)]:
 r=read(f);assert len(r)==n
 for name in r.dtype.names:
    if r[name].dtype.kind=='f':assert np.isfinite(r[name]).all()
 print(f,n)
r=read('route')
for split in ('prior','fresh'):
 for cor in (0,.9):
    z=r[(r['split']==split)&(r['noise']==.02)&(r['correlation']==cor)]
    print(split,cor,[round(z[k].mean(),6) for k in ('bound','band','shell','chosen')])
for k in ('bound','band','shell'):
 r=read('route');r=r[r['split']=='prior']
 a=read('radial' if k=='shell' else 'stable')
 a=a[a['mode']=='shell'] if k=='shell' else a[(a['law']=='paired')&(a['method']==k)]
 assert np.allclose(r[k],a['forecast'])
W=np.load('shared.npz')['T']
u=waves(9,.15,1)[0];v=u.copy();v[:,24:]+=10
assert np.array_equal(apply(u,W)[:,:,16:24],apply(v,W)[:,:,16:24])
print('causal check passed')
