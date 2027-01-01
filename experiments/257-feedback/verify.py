from feedback import *
from report import r,d,scores
rng=np.random.default_rng(7)
A=rng.normal(size=(256,16,16)); c=rng.random((2,256))
assert np.max(abs(flux(A,c).sum(0)))<1e-10
assert not flux(np.ones_like(A),c).any()
assert len(r)==6400 and len(d)==3840
assert all(np.isfinite(float(x["error"])) for x in r+d)
for kind in ('bands','patches'):
    a,G=run(11,kind,record=True)
    assert np.allclose(G,np.load(kind+'.npy'))
    assert np.array_equal(G[80],G[81])
    assert np.isclose(a[-1][6]*100,scores(kind,'learn')[0])
    for t in [0,4,8,16,32,48,64,80]:
        assert np.array_equal(scores(kind,'learn',0,t),scores(kind,'frozen',0,t))
print('Passed conservation, constant field, counts, finite errors, replay, switch continuity and frozen control checks.')
