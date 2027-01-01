import numpy as np, ctypes as ct, csv,sys
from multiprocessing import Pool
f=ct.CDLL('./wave.so').wave
arr=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
f.argtypes=[arr,ct.c_int,ct.c_double,arr];f.restype=ct.c_double
def run(args):
 seed,dt=args
 z=np.load('prior/seed%d_0.04.npz'%seed)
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
 control=[pulse(broad,k)[0] for k in range(4)]
 rng=np.random.default_rng(9823+seed)
 flip=int(rng.integers(2))
 names=['blind','fast','slow','mix','sham']
 W=np.zeros((5,2,64,64))
 rows=[]
 for t in range(64):
    bit=int(rng.integers(2))
    # Random cyclic rotation balances every individual position in expectation
    a,b,c=np.roll([0,1,2] if bit else [2,1,0],rng.integers(3))
    def oriented(i,j,k):
        u,v,w=[ref[idx][1] for idx in (i,j,k)]
        return .8*np.tanh((v-u)*(w-v)*(u-w)/.0005)
    x=oriented(a,b,c)
    truth=1+2*(bit^flip^int(t>=32)^int(rng.random()<.15))
    sham=x*rng.choice([-1,1])
    for j,name in enumerate(names):
        feature=[.8,x,x,x,sham][j]
        weights=[1,0] if j!=2 and j!=3 else ([0,1] if j==2 else [.5,.5])
        g=np.clip(broad+feature*(weights[0]*W[j,0]+weights[1]*W[j,1]),0,1)
        # Diagnostic only. Closest calibration trace restricted to possible target pair.
        score=np.mean((g-ref[1][1])**2)-np.mean((g-ref[3][1])**2)
        correct=.5 if score==0 else float((score>0)==(truth==3))
        v,m=pulse(g,truth)
        rows.append([seed,t,a,b,c,truth,name,correct,v,control[truth],ref[truth][0]])
        for h,rate in enumerate([.45,.07]):
            W[j,h]+=rate*feature*(m-broad-feature*W[j,h])
        if seed==0 and j==1 and t in [31,63]:
            np.savez('cyclemap%d_%s.npz'%(t,dt),p=broad+oriented(0,1,2)*W[j,0],b=broad)
 with open('cycle%d_%s.csv'%(seed,dt),'w') as file:
    out=csv.writer(file);out.writerow('seed step first second third actual model correct latency broad none'.split());out.writerows(rows)
 print(seed,dt,flush=True)
if __name__=='__main__':
 with Pool(4) as pool:pool.map(run,[(i,.04) for i in range(12)]+[(i,.02) for i in range(2)],chunksize=1)
