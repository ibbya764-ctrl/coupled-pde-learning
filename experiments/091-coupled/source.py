import numpy as np, csv
from multiprocessing import Pool
N=16
LAGS=[0,1,2,3,4,6,8,12,16]
SPACE=[(0,0)]+[(dy,dx) for h in (1,2,4) for dy,dx in [(0,h),(0,-h),(h,0),(-h,0),(h,h),(h,-h),(-h,h),(-h,-h)]]
TRAIN=np.array([.1,.15,.225,.3])
def waves(seed,dt,count,speed=1,band=(1,3.4),length=44):
    r=np.random.default_rng(seed);y,x=np.indices((N,N))*2*np.pi/N
    ks=[(a,b) for a in range(-7,8) for b in range(-7,8) if band[0]<=np.hypot(a,b)<=band[1]]
    F=np.zeros((5,count,length,N,N))
    for _ in range(7):
        k,l=np.array(ks)[r.integers(len(ks),size=count)].T[:,:,None,None,None]
        q=k*k+l*l;omega=speed*np.sqrt(q)
        z=k*x+l*y-omega*np.arange(length)[None,:,None,None]*dt+r.uniform(0,2*np.pi,(count,1,1,1))
        h=np.cos(z)/np.sqrt(3.5);s=np.sin(z)/np.sqrt(3.5)
        F[0]+=h;F[1]+=omega*s;F[2]-=k*s;F[3]-=l*s;F[4]-=q*h
    return F
