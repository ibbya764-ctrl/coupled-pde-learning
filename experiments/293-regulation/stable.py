from run import *
def spectral(C,ts):
    D=np.zeros((8,128,128))
    for i,c in enumerate(C):
        j=i%8;k=(i+1)%8
        D[i//8,16*j:16*j+16,16*k:16*k+16]=c
    lam,U=np.linalg.eigh(D+T(D))
    V=U.reshape(64,16,128)
    for t in ts:
        c=np.polynomial.chebyshev.chebval(lam/2,[0]*t+[1])
        yield (V*np.repeat(c,8,axis=0)[:,None,:])@T(V)
def trial2(job):
    s,k=job
    w=np.load(f'W_{s}_{k}_8.npy')
    X,Y,R=data(s,k);rows=[]
    for m in ['designed','0','0.00025','0.0005','0.001']:
        if m=='designed':C=react(react(edges(w)))
        else:C=edges(regulate(w,s,steps=500,rate=.01,margin=float(m)))
        rho=radii(C)
        ts=[8,64,128,512]
        for t,H in zip(ts,spectral(C,ts)):
            rows.append([s,k,m,t,rho.max(),sum(rho>2+1e-10),*metrics(H@(w@T(w)),X,Y,R,k==1 and t==8)])
    return rows
if __name__=='__main__':
    with Pool(3) as p,open('margins.csv','w') as f:
        wr=csv.writer(f);wr.writerow('seed kind method step radius unstable error signed invariant same reflected'.split())
        for rows in p.imap(trial2,[(s,k) for s in range(1201,1213) for k in [0,1]]):wr.writerows(rows);f.flush()
