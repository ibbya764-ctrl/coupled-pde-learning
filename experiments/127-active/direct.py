from dynamics import *
def plastic(X,Y,epochs,mu=.65,D=.16,w=None):
    if w is None:w=np.zeros((16,16,12))
    for _ in range(epochs):
        for x,y in zip(X.reshape(-1,16,16,12),Y.reshape(-1,16,16)):
            e=y-(w*x).sum(-1)
            w=w+mu*x*(e/(.001+(x*x).sum(-1)))[...,None]
            if D:w=(1-4*D)*w+D*sum(np.roll(w,s,j) for j in (0,1) for s in [-1,1])
    return w
def test(seed):
    rng=np.random.default_rng(2700000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=world(rng,P,Q,12,seed%2);v,u=world(rng,P,Q,12,seed%2)
    R,T=prepare(f,lambda m:evolve(m,400,.9))
    rows=[]
    X,Y=examples(f,R,T)
    Z=np.concatenate([X,Y[...,None]],-1).reshape(-1,256,13)
    C=diffuse(np.einsum('tij,tik->ijk',Z,Z))
    def log(name,w):
        rows.append([seed,name,err(predict(v,R,T,w),u[:,15]),fscore(R,P),fscore(T,Q),*w.mean((0,1))])
    log('relax',evolve(C,400,.9).reshape(16,16,12))
    w=None;prev=0
    for k in [1,4,12]:
        w=plastic(X,Y,k-prev,w=w);prev=k;log('pass'+str(k),w)
    log('isolated',plastic(X,Y,12,D=0))
    log('annealed',plastic(X,Y,2,mu=.06,w=w))
    return rows
if __name__=='__main__':write('direct',header,test)
