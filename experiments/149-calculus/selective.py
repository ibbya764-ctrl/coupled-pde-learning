from waves_test import *
def share(w,limit):
    # For each edge freeze a conductivity inferred only from fitted rules.
    edges=[]
    for j in [0,1]:
        dw=np.roll(w,-1,j)-w
        edges.append(1/(1+((dw*dw).sum(-1,keepdims=True)/limit**2)**3))
    z=w.copy()
    for _ in range(12):
        change=0
        for j in [0,1]:
            f=edges[j]*(np.roll(z,-1,j)-z)
            change+=f-np.roll(f,1,j)
        z+=.16*change
    return z
def trial(seed):
    r=np.random.default_rng(11800000+seed);rows=[]
    y=np.arange(16);shift=r.integers(16)
    for name,c in [('flat',np.ones(16)),('smooth',1+.4*np.cos((y-shift)*np.pi/8)),('step',np.where((y-shift)%16<8,.6,1.4))]:
        U,V,_=movie(r,48,c,[1,2,3,4],[-dt,0,dt])
        X=inputs(U[1],V[1]);Y=(U[2]-U[0])/(2*dt)
        X+=r.normal(0,.006,X.shape);Y+=r.normal(0,.024,Y.shape)
        w=plastic(X,Y,12,D=0)
        w=plastic(X,Y,2,mu=.06,D=0,w=w)
        methods={'isolated':w,'uniform':share(w,1e8),'selective':share(w,.08)}
        for band,k in [('familiar',[1,2,3,4]),('short',[5,6])]:
            T=movie(r,24,c,k,[0,dt,13*dt])
            for method,z in methods.items():
                rate,forecast=measure(*T,z)
                rows.append([seed,name,method,band,rate,forecast])
    return rows
if __name__=='__main__':write('selective','seed profile method band rate forecast',trial)
