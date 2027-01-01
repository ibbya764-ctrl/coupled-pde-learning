from mass import *
import csv
rows=list(csv.DictReader(open('mass.csv')))
assert len(rows)==1152
for row in rows:
    if row['method'] in ('loading','both'):assert float(row['radius'])<=2+1e-10
for kind in [0,1]:
    s=1301
    W=np.load(f'W_{s}_{kind}_8.npy')
    x,y,r=data(s,kind)
    V=regulate(W,s,steps=500,rate=.01)
    I,C,L=loadfield(V)
    M=L@T(L)
    u=np.zeros((64,16,1));i=4
    u[i,:,0]=W[i]@W[i].T@x[0,i]
    inp=u.copy()
    prev=u
    u=.5*np.linalg.solve(M,step(C,u))
    j=1
    for t,H in zip([8,64,512],spectral(I@C@T(I[nb[1]]),[8,64,512])):
        while j<t:
            prev,u=u,np.linalg.solve(M,step(C,u))-prev
            j+=1
        assert np.allclose(u[i],(T(I)@H@T(L))[i]@inp[i],atol=1e-8,rtol=0)
print('All stabilised spectra passed. Direct local recurrence and spectral evaluations agree at 8, 64 and 512 steps in both geometries.')
