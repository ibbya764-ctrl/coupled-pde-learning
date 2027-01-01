from connection import *
def scaled(X,Y):
    W=np.zeros((2,16,16,2,2))
    for k,(a,b) in enumerate(zip(X,Y)):
        power=(a*a).sum(-1)+.001
        for j in [0,1]:
            err=np.roll(b[j],-1,j)-apply(W[j],a)
            W[j]+=min(.85,4/(k+1))*err[...,None]*a[...,None,:]/power[...,None,None]
    return W
