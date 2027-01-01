from pulse import *
for kind in [0,1]:
    seed=1101
    x,y,r=data(seed,kind)
    w=np.load(f'W_{seed}_{kind}_8.npy')
    C=edges(w);P=w@T(w)
    for n in range(3):
        Q=.5*(C@T(C)+(T(C)@C)[nb[3]])
        for mode,p in [('wave',None),('memory',P),('memory',Q),('memory',2*Q-Q@Q)]:
            a=propagate(C,mode,32,p)
            print(kind,n,mode, 'P' if p is P else 'Q' if p is Q else '-',np.round([metrics(a[t],x,y,r,kind and t==8)[:2] for t in [8,16,32]],2).flatten(), 'filter',np.round([metrics(a[t]@P,x,y,r,kind and t==8)[0] for t in [8,16,32]],1))
        C=react(C)
