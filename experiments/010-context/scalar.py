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
 # Predict using one scalar then deploy full stored template
 table={(p,t):pulse(ref[p][1],t)[0] for p in [1,3] for t in [1,3]}
 null={k:pulse(broad,k)[0] for k in [1,3]}
 with open('cycle%d_%s.csv'%(seed,dt)) as inp:
    rows=[r for r in csv.DictReader(inp) if r['model']=='fast']
 value=0;out=[]
 for r in rows:
    s=1 if (int(r['second'])-int(r['first']))%3==1 else -1
    k=int(r['actual'])
    p=1 if s*value>0 else 3
    out.append([seed,r['step'],k,p if value else -1,null[k] if not value else table[p,k],float(r['latency'])])
    value=.7*value+.3*(1 if k==1 else -1)*s
 return out
if __name__=='__main__':
 data=np.array([run((i,.04)) for i in range(12)],float)
 np.savetxt('scalar.csv',data.reshape(-1,6),delimiter=',',header='seed,step,actual,prediction,template_time,field_time')
 print(data.mean((0,1))[-2:],(data[:,:,4].mean(1)<data[:,:,5].mean(1)).sum())
