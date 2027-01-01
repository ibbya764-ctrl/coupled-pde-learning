from stable import *
def loadfield(V):
    C=edges(V)
    Q=.5*(C@T(C)+(T(C)@C)[nb[3]])
    L=np.linalg.cholesky((np.eye(16)+Q)/2)
    return np.linalg.inv(L),C,L
def job2(job):
    s,k=job
    train,panel,_,_=setup(s,True,k)
    pair,x=train(2400)
    w=learn(pair,x,8,s,b=.5,gamma=2)
    np.save(f'W_{s}_{k}_8.npy',w)
    X,Y,R=panel(32)
    rows=[]
    for disturbed in [0,1]:
        a=w.copy()
        if disturbed:a*=np.random.default_rng(s+89000).uniform(.9,1.1,(64,1,1))
        V=regulate(a,s,'direction',steps=500,rate=.01)
        for m in ['designed','loading','both','direction']:
            if m=='designed':C=react(react(edges(a)))
            if m=='direction':C=edges(V)
            if m in ['loading','both']:
                I,C,L=loadfield(V if m=='both' else a)
                C=I@C@T(I[nb[1]])
            rho=radii(C)
            ts=[8,16,64,128,256,512]
            for t,H in zip(ts,spectral(C,ts)):
                if m in ['loading','both']:H=T(I)@H@T(L)
                rows.append([s,k,m,disturbed,t,rho.max(),sum(rho>2+1e-10),*metrics(H@(w@T(w)),X,Y,R,k==1 and t==8)])
    return rows
if __name__=='__main__':
    with Pool(3) as p,open('mass.csv','w') as f:
        wr=csv.writer(f);wr.writerow('seed kind method disturbed step radius unstable error signed invariant same reflected'.split())
        for rows in p.imap(job2,[(s,k) for s in range(1301,1313) for k in [0,1]]):wr.writerows(rows);f.flush()
