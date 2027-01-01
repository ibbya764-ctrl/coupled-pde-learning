from trial import *
tr,te,*_=setup(1001,True)
p,x=tr(100);u,y=te(4)
for b,l,g in [(.5,0,2),(.5,.04,0),(0,0,2)]:
    assert np.allclose(learn(p,x,8,1001,l,b,gamma=g),fit(p,x,8,1001,'on',l,b,g),atol=1e-10,rtol=0)
assert np.all(p[np.arange(100)[:,None],p]==np.arange(N))
assert np.all(dist[np.arange(N),p]==1)
print("1200-step maximum transport deficit",np.max(abs(K-1)))
assert np.max(abs(heat(2400)-1))<1e-7
w=np.load('coupled_1001.npy')
a=np.zeros((64,8));q=u[0,3]@w[3];a[3]=q
for _ in range(1200):a=diffuse(a,.2);a[3]=q
assert np.allclose(a,K[:,3,None]*q)
print('C vs NumPy, neighbour pairs, heat convergence, explicit propagation and batched kernel passed.')
