"""Run with Python, numpy, scipy and matplotlib. All units dimensionless."""
import numpy as np
from scipy.sparse import coo_matrix
import matplotlib.pyplot as plt
import csv
N=64
Y,X=np.indices((N,N))
r=np.hypot(X-32,Y-32)
def grow(seed):
    u,v=np.random.default_rng(seed).normal(0,.01,(2,N,N))+np.array([1,.9])[:,None,None]
    k=2*np.pi*np.fft.fftfreq(N)
    q=k[:,None]**2+k**2
    for _ in range(2000):
        s=u*u*v
        u=np.fft.ifft2(np.fft.fft2(u+.05*(.1-u+s))/(1+.05*q)).real
        v=np.fft.ifft2(np.fft.fft2(v+.05*(.9-s))/(1+q)).real
    return u
def pulse(D,dt):
    # Periodic conservative flux, arithmetic face averaging. Reset fast fields.
    i=np.arange(N*N).reshape(N,N)
    rows=[];cols=[];vals=[]
    for axis in (0,1):
        j=np.roll(i,1,axis)
        c=(D+np.roll(D,1,axis))/2
        rows.extend([i,j,i,j]);cols.extend([j,i,i,j]);vals.extend([c,c,-c,-c])
    L=coo_matrix((np.ravel(vals),(np.ravel(rows),np.ravel(cols)))).tocsr()
    V=(r.ravel()<=3).astype(float)
    w=V*0; m=V*0; hit=np.full(V.shape,np.inf)
    for n in range(round(40/dt)):
        hit[(V>.5)&np.isinf(hit)]=n*dt
        m+=dt*(.1*V**2*(1-m)-.003*m)
        V,w=V+dt*(L@V+4*V*(1-V)*(V-.16)-w),w+dt*.025*(V-2*w)
    assert np.isfinite(V).all() and V.max()<1.1
    return hit.reshape(N,N),m.reshape(N,N)
def metrics(h):
    mask=(r>=18)&(r<22)
    return np.mean(h[mask]<=32),np.median(h[mask])
rows=[]
for seed in range(6):
    u=grow(seed)
    D=.32+1.05*u/(1+u)
    for dt in [.05,.025]:
        h,m=pulse(D,dt)
        for label,d in [('base',D),('uniform',np.full_like(D,D.mean())),('trace',D*(1+m)),('shifted',D*(1+np.roll(m,32,axis=1))),('mean trace',D*(1+m.mean()))]:
            a=h if label=='base' else pulse(d,dt)[0]
            rows.append([seed,dt,label,*metrics(a)])
            if seed==0 and dt==.025:
                if label=='trace': trained=a
                if label=='base': first=h; structure=u; trace=m
    print(seed,rows[-5:],flush=True)
with open('results.csv','w') as f:
    writer=csv.writer(f);writer.writerow(['seed','step','condition','fraction_by_32','median_arrival']);writer.writerows(rows)
for seed in range(6):
    u=grow(seed)
    d=np.full_like(u,(.32+1.05*u/(1+u)).mean())
    _,m=pulse(d,.025)
    rows.append([seed,.025,'uniform trace',*metrics(pulse(d*(1+m),.025)[0])])
with open('results.csv','w') as f:
    writer=csv.writer(f);writer.writerow(['seed','step','condition','fraction_by_32','median_arrival']);writer.writerows(rows)
for step,label in sorted(set((x[1],x[2]) for x in rows)):
    a=[x[-1] for x in rows if x[1:3]==[step,label]]
    print(step,label,np.mean(a),min(a),max(a))
fig,axes=plt.subplots(2,2,figsize=(8,7),layout='constrained')
for ax,data,title,cmap,hi in zip(axes.flat,[structure,trace,first,trained],['1   Spontaneous pattern (u)','2   Stored activity (m)','3   First arrival time','4   Repeat arrival time'],['viridis','magma','cividis_r','cividis_r'],[structure.max(),trace.max(),40,40]):
    im=ax.imshow(np.ma.masked_invalid(data),cmap=cmap,vmin=0,vmax=hi)
    ax.set_title(title,loc='left');ax.set_xticks([]);ax.set_yticks([])
    fig.colorbar(im,ax=ax,shrink=.8)
    if hi==40:
        ax.contour(np.minimum(data,40),[20],colors='tomato',linewidths=2)
fig.suptitle('Pulse propagation on a patterned surface  /  Seed 0',fontsize=15)
fig.supxlabel('Red line marks the front at time 20. White areas were unreached by time 40.',fontsize=10)
fig.savefig('pulse.png',dpi=150)
