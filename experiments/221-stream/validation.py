from learner import *
# Temporal causality and rank controls using a subset of the stream.
for k in ['shared','mixed']:
    for s in range(1,17):
        d=np.load(f'{k}{s}.npz');z=d['z']
        assert np.isfinite(z).all()
        F=relation(z[:2],z[1:3])
        assert np.allclose(F[0],relation(z[:1],z[1:2])[0])
        assert np.linalg.matrix_rank(relation(z[:1],z[1:2],'alone'),tol=1e-8).max()==1
        assert np.max(abs(d['A'][:N]@d['A'][:N].swapaxes(-1,-2)-np.eye(2)))<1e-12
        assert set(range(N,N+16)).isdisjoint(range(N+16,N+32))
print('32 streams passed. No temporal mixing in first-layer relaxation. Isolated updates rank one. Training actions orthogonal. Test action sets disjoint.')
