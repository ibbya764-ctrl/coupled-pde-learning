from feedback import *
from fast import learn
def radii(C):
    D=np.zeros((8,128,128))
    for i,c in enumerate(C):
        j=i%8;k=(i+1)%8
        D[i//8,16*j:16*j+16,16*k:16*k+16]=c
    return np.max(abs(np.linalg.eigvalsh(D+T(D))),axis=1)
def job(args):
    seed,kind=args
    train,panel,_,_=setup(seed,True,kind)
    pair,x=train(2400)
    w=learn(pair,x,8,seed,b=.5,gamma=2)
    np.save(f'W_{seed}_{kind}_8.npy',w)
    X,Y,R=panel(32)
    rows=[]
    for m in ['raw','designed','direction','scalar','unfiltered','disturbed','designed_disturbed']:
        V=w.copy()
        if 'disturbed' in m:V*=np.random.default_rng(seed+89000).uniform(.9,1.1,(64,1,1))
        if m not in ['raw','designed','designed_disturbed']:
            V=regulate(V,seed,m,steps=500,rate=.01,batch=8)
        C=edges(V)
        if m.startswith('designed'):C=react(react(C))
        if m=='direction':np.save(f'V_{seed}_{kind}.npy',V)
        rho=radii(C)
        resp=propagate(C,'wave',64)
        for t in [8,16,32,64]:
            rows.append([seed,kind,m,t,rho.max(),sum(rho>2+1e-10),*metrics(resp[t]@(w@T(w)),X,Y,R,kind==1 and t==8)])
    return rows
if __name__=='__main__':
    with Pool(3) as p,open('results.csv','w') as f:
        wr=csv.writer(f);wr.writerow('seed kind method step radius unstable error signed invariant same reflected'.split())
        for rows in p.imap(job,[(s,k) for s in range(1201,1213) for k in [0,1]]):
            wr.writerows(rows);f.flush()
