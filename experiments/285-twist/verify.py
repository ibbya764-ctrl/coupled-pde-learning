from twist import *
from diagnose import check
for t in [False,True,'point','double']:
    train,panel,_,_=setup(1101,True,t)
    p,x=train(100)
    assert np.all(p[np.arange(100)[:,None],p]==np.arange(64))
    assert np.allclose(learn(p,x,8,1,b=.5,gamma=2),fit(p,x,8,1,'on',alpha=.5,gamma=2))
    k=int(t) if type(t)==bool else t
    w=np.load(f'W_1101_{k}_8.npy')
    a=check(w)
    assert np.allclose(a,check(w@np.linalg.qr(np.random.default_rng(100).normal(size=(8,8)))[0]),atol=1e-5)
    # Re-express each signal subspace with a random basis and check cycle parity
    v=np.linalg.svd(w,full_matrices=False)[2][:,:4]
    def parity(v):
        return np.sign(np.linalg.det(v@v[nb[1]].swapaxes(-1,-2))).reshape(8,8).prod(1)
    assert (parity(v)==parity(np.linalg.qr(np.random.default_rng(960).normal(size=(64,4,4)))[0]@v)).all()
    X,Y,R=panel(4)
    assert np.allclose(path(X,w,[1]),np.stack([X[:,i]@w[i]@w[j].T for i,j in enumerate(nb[1])],1))
r=list(csv.DictReader(open('results.csv')))
assert len(r)==72
for s in range(1101,1113):
    for t in [False,True]:
        train,panel,_,_=setup(s,True,t);train(2400)
        X,Y,R=panel(64)
        W=np.load(f'W_{s}_{int(t)}_8.npy')
        row=next(a for a in r if int(a['seed'])==s and a['twist']==str(t) and a['k']=='8')
        assert np.isclose(err(path(X,W,[1]*8),R if t else Y),float(row['loop']))
print('Passed pair, C/NumPy, basis-invariance, path and 24 saved-model replay checks.')
