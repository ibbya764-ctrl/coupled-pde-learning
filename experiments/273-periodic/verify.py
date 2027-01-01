import numpy as np
from period import world
for seed in range(801,813):
    basis=np.linalg.qr(np.random.default_rng(257000+seed).normal(size=(16,16)))[0]
    for mode in ['arc','loop','pair','isolated']:
        X,Y,W,Z,U,V,tr,te=world(seed,mode,320)
        def phases(A):
            h=A@basis.T
            s=np.stack([h[:,:,:8]+h[:,:,8:],h[:,:,:8]-h[:,:,8:]],axis=2)
            return np.fft.rfft(s,axis=-1)[...,1]
        for x,y,angles in [(X,Y,tr),(W,Z,te),(U,V,te)]:
            shifts=np.angle((phases(y)*phases(x).conj()).mean(axis=1))*[-1,1]
            assert np.max(abs(np.angle(np.exp(1j*(shifts-angles)))))<.05
print('Observed shifts match declared shifts within 0.05 radians for every site and panel.')
