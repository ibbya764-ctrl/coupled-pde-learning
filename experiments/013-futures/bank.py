import numpy as np, ctypes as ct, csv,sys
from multiprocessing import Pool
f=ct.CDLL('./wave.so').wave
arr=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
f.argtypes=[arr,ct.c_int,ct.c_double,arr];f.restype=ct.c_double
def run(args):
 seed,dt=args
 z=np.load('base/prior/seed%d_0.04.npz'%seed)
 d=z['D']
 def pulse(g,k):
    p=d*(1+1.5*g)
    p*=d.mean()/p.mean()
    assert dt*(4*p.max()+4)<2
    m=np.zeros_like(p)
    t=f(np.ascontiguousarray(p),int(k),dt,m)
    assert 0<t<32 and np.isfinite(m).all() and m.max()<1.001
    return t,m
 ref=[pulse(0,k) for k in range(4)]
 assert max(abs(ref[k][0]-z['times'][0,0,k]) for k in range(4))<.25
 broad=np.mean([m for _,m in ref],0)
 y,x=np.indices((64,64)); paths=[]
 for end in [48,16]:
    dist=np.hypot(x-32,y-np.clip(y,min(end,32),max(end,32)))
    paths.append(np.exp(-.5*(dist/4)**2))
 fields=[broad]+[(1-a)*p+a*q for p,q in [(ref[1][1],ref[3][1]),paths] for a in np.linspace(0,1,11)]
 times=np.array([[pulse(g,k)[0] for k in (1,3)] for g in fields])
 np.savez('bank%d_%g.npz'%(seed,dt),times=times,traces=np.stack([m for _,m in ref]),paths=paths)
 print(seed,dt,flush=True)
if __name__=='__main__':
 with Pool(4) as p:p.map(run,[(i,.04) for i in range(12)]+[(i,.02) for i in range(2)])
