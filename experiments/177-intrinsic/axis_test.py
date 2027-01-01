from physical import *
def check():
    r=np.random.default_rng(190001);m=np.load('model1.npz')
    c=r.uniform(.85,1.15,(16,16));d=r.uniform(-.14,.14,c.shape)
    X,Y,A,H,U,V=sample(r,c,d,0.)
    q=infer(X,Y,m['w'],m['B'],8).mean(2)
    def rate(q):return m['w']+(q@m['B'])[:,:,None,:]
    W=rate(q)
    assert W.shape==(16,16,1,12)
    u,v=rollout(A[1],H[1],W)
    # The tiny vertical inputs require using the same neighbours, so test batch equivalence.
    for i in range(16):
        p,s=rollout(A[1,i:i+1],H[1,i:i+1],W[i:i+1])
        np.testing.assert_allclose(u[i],p[0]);np.testing.assert_allclose(v[i],s[0])
    e=np.linalg.norm(np.stack([u-U,v-V]))/np.linalg.norm(np.stack([U,V]))
    assert e<.15
    print('Clean observed-condition wave error',e)
if __name__=='__main__':check()
