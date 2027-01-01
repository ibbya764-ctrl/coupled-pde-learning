from width import *
for kind in [0,1]:
    w=np.load(f'W_1102_{kind}_8.npy')
    x,y,r=data(1102,kind)
    C=react(react(edges(w)))
    P=w@T(w)
    for v,width,t,lag,H in echoes(C):
        if lag:continue
        j=3
        a=np.zeros((64,16,1));a[j,:,0]=P[j]@x[0,j]
        for _ in range(width):a=.5*a+.25*step(C,a)
        a*=[1,2,8/3,3.2][width]
        prev=a
        a=(1-v*v)*a+v*v*.5*step(C,a)
        for _ in range(1,t):prev,a=a,2*(1-v*v)*a+v*v*step(C,a)-prev
        assert np.allclose(a[j,:,0],H[j]@P[j]@x[0,j],atol=1e-10,rtol=0)
    # Check one-way relay against eight direct updates.
    z=x.copy()
    for _ in range(8):
        z=np.einsum('bsi,sji->bsj',z[:,nb[1]],edges(w))
    assert np.allclose(z,np.einsum('bsi,sji->bsj',x,propagate(edges(w),'hop',8)[8]))
print('Passed explicit single-source evolution vs spectral solution for 40 setups and direct relay checks.')
