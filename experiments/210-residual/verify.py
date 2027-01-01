from experiment import *
for seed in range(1,17):
 d=np.load(f'cache{seed}curved.npz');p=d['perm'];J=d['ix']
 assert np.array_equal(p[J],np.array([np.roll(np.arange(256).reshape(16,16),1,h).ravel()[p] for h in range(2)]))
 W=d['W'];rng=np.random.default_rng(seed)
 mask=rng.random(J.shape)<.15
 X=rng.normal(size=W.shape)*mask[...,None,None]
 def E(f):
    a,b=f
    return .5*((a@b[J[0]]-b@a[J[1]])**2).sum()
 F,H=evolve_maps(J,W,mask,.08,1)
 delta=1e-6
 diff=(E(W+delta*X)-E(W-delta*X))/(2*delta)
 assert np.isclose(diff,((W-F)*X).sum()/.08,rtol=1e-6,atol=1e-7)
for kind in ['rough','rotation','stretch']:
 H=np.load(kind+'_residual.npy')
 print(kind,H[0],H[-1],np.max(np.diff(H)))
print('Verified shifts and directional gradients for all 16 seeds')
