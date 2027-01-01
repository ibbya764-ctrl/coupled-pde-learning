from pulse import *
def adjust(w,mode,n,rate=.1):
    w=w.copy()
    for j in range(n):
        P=T(w)@w
        back=.5*(P[nb[1]]+P[nb[3]])
        Z=P@back@P
        E=P-Z
        if mode=='scalar':
            E=np.eye(8)[None]*np.trace(E,axis1=1,axis2=2)[:,None,None]/4
        if mode=='slow':E=P@E@P
        w+=rate*w@E
    return w
def score(w,V,d):
    x,y,r=d;C=edges(V);a=propagate(C,'wave',64)
    return np.round([metrics(a[t]@(w@T(w)),x,y,r,t==8)[0] for t in [8,16,32,64]],2)
if __name__=='__main__':
    d=data(1101,1);w=np.load('W_1101_1_8.npy')
    for m in ('raw','slow','scalar'):
        for n in [2,5,10,20,40]:
            V=adjust(w,m,n)
            print(m,n,score(w,V,d),np.linalg.svd(V,compute_uv=False).mean(0)[:5].round(3))
