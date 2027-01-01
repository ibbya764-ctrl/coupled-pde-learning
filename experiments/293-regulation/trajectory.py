from mass import *
def trajectories(s):
    W=np.load(f'W_{s}_1_8.npy')
    X,Y,R=data(s,1)
    rows=[]
    for d in [0,1]:
        A=W.copy()
        if d:A*=np.random.default_rng(s+89000).uniform(.9,1.1,(64,1,1))
        for m in ('both','designed'):
            if m=='both':
                V=regulate(A,s,steps=500,rate=.01)
                I,C,L=loadfield(V)
                C=I@C@T(I[nb[1]])
            else:C=react(react(edges(A)))
            for j,H in enumerate(spectral(C,range(8,513,8)),1):
                if m=='both':H=T(I)@H@T(L)
                rows.append([s,d,m,j,*metrics(H@(W@T(W)),X,Y,R,j%2)])
    return rows
if __name__=='__main__':
    with Pool(3) as p,open('trajectory.csv','w') as f:
        wr=csv.writer(f);wr.writerow('seed disturbed method lap error signed invariant same reflected'.split())
        for rows in p.imap(trajectories,range(1301,1313)):wr.writerows(rows);f.flush()
