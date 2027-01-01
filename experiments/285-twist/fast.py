from medium import *
import ctypes as ct
C=ct.CDLL('./step.so').evolve
C.argtypes=[ct.c_int,ct.c_int]+[ct.c_void_p]*3+[ct.c_double]*4
C.restype=None
def learn(pair,x,k,seed,l=0,b=1,w=None,rate=.08,gamma=0):
    if w is None:w=np.random.default_rng(seed+896).normal(0,.1,(N,16,k))
    assert w.flags.c_contiguous and x.flags.c_contiguous and pair.flags.c_contiguous and k<=16 and pair.dtype==np.int64 and x.dtype==w.dtype==np.float64 and pair.shape==(len(x),64) and w.shape==(64,16,k) and x.shape[1:]==(64,16) and pair.min()>=0 and pair.max()<64
    C(len(x),k,w.ctypes.data,pair.ctypes.data,x.ctypes.data,l,b,rate,gamma)
    return w
if __name__=='__main__':
    train,test,*_=setup(1,True)
    p,x=train(3000);u,y=test(4)
    assert np.allclose(learn(p[:20],x[:20],8,1,.01,.8),fit(p[:20],x[:20],8,1,'on',.01,.8))
    for l,b in [(0,1),(.005,1),(.015,1),(.03,1),(.01,.9),(.03,.9),(.03,.75)]:
        w=learn(p,x,8,1,l,b)
        print(l,b,measure(w,u,y)[[0,1,4,8]].round(2),np.linalg.svd(w[0],compute_uv=False).round(2))
