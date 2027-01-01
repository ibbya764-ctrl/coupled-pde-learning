from pulse import *
def echoes(C):
    D=np.zeros((8,128,128))
    for i,c in enumerate(C):
        j=i%8;k=(i+1)%8
        D[i//8,16*j:16*j+16,16*k:16*k+16]=c
    lam,U=np.linalg.eigh(D+T(D))
    assert abs(lam).max()<=2+1e-10
    for v in [1.,.95,8/9,.8,.5]:
        t=round(8/v)
        freq=np.arccos(np.clip(1-v*v+v*v*lam/2,-1,1))
        for width in [0,1,2,3]:
            # Apply local diffusion width times. Fix source peak for ideal scalar transport.
            scale=np.array([1,2,8/3,3.2])[width]
            fac=scale*(.5+.25*lam)**width
            blocks=U.reshape(64,16,128)
            for lag in [0,1,2]:
                A=(blocks*np.repeat(fac*np.cos((t+lag)*freq),8,axis=0)[:,None,:])@T(blocks)
                yield v,width,t,lag,A
if __name__=='__main__':
    with open('width.csv','w') as f:
        wr=csv.writer(f);wr.writerow('seed kind speed width time lag error signed invariant same reflected'.split())
        for s in range(1102,1113):
            for kind in [0,1]:
                w=np.load(f'W_{s}_{kind}_8.npy')
                X,Y,R=data(s,kind)
                C=react(react(edges(w)))
                for v,width,t,lag,H in echoes(C):
                    wr.writerow([s,kind,v,width,t,lag,*metrics(H@(w@T(w)),X,Y,R,kind==1)])
