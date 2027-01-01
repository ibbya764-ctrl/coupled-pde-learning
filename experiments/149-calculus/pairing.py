from reuse import *
def allpairs(X,seed):
    sub=np.stack([teacher(np.delete(np.delete(X,i,axis=1),j,axis=2),seed) for i in range(3) for j in range(3)],1)
    return (X.reshape(-1,9,1)*sub[:,None,:]).reshape(-1,81)
def trial(seed):
    r=np.random.default_rng(9710000+seed);rows=[]
    A=sample(r,3,4096);Y=teacher(A,seed)
    F=allpairs(A,seed).reshape(64,8,8,81)
    test=sample(r,3,512);val=teacher(test,seed);Z=allpairs(test,seed)
    for method in ['field','isolated','shuffle']:
        y=(r.permutation(Y) if method=='shuffle' else Y).reshape(64,8,8)
        w=np.zeros((8,8,81))
        for t in range(1600):
            f=F[t%64];e=y[t%64]-(w*f).sum(-1)
            w+=.7*f*(e/(.0001+(f*f).sum(-1)))[...,None]
            if method!='isolated':w=.4*w+.15*sum(np.roll(w,s,j) for s in [-1,1] for j in [0,1])
        M=w.mean((0,1)).reshape(9,9)
        guess=np.argmax(abs(M),axis=1)
        chosen=M[np.arange(9),guess].reshape(3,3)
        ratio=(chosen[:,:-1]*chosen[:,1:]).sum()/(chosen[:,:-1]**2).sum()
        rows.append([seed,method,(guess==np.arange(9)).mean(),np.sum(M.diagonal()**2)/np.sum(M**2),ratio,stats(Z@M.ravel(),val)[0],*M.ravel()])
    return rows
if __name__=='__main__':save(trial,'pairing','seed method matches fraction ratio error '+' '.join('p'+str(i) for i in range(81)))
