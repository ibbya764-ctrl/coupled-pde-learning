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
 rng=np.random.default_rng(2100+seed)
 mapping=rng.permutation(4)
 rows=[]
 for cue,k in enumerate(mapping):
    G=[broad.copy() for _ in range(3)]
    for epoch in range(30):
        goal=(k+2*(epoch>=12))%4
        if epoch<24: event=goal if rng.random()<.85 else (goal+rng.integers(1,4))%4
        else:event=rng.integers(4)
        times=[pulse(g,event) for g in G]
        rows.append([seed,cue,epoch,goal,event,ref[event][0],control[event],*[v for v,m in times]])
        if epoch>=24:continue
        # Simple trace update. Feedback compares response to a matched broad replay.
        for j,(v,m) in enumerate(times):
            if j==2 and epoch>=12:continue
            rate=.25 if j!=1 else np.clip(.25+.11*(v-control[event]),.06,.65)
            G[j]+=rate*(m-G[j])
        if seed==0 and cue==0 and epoch in (11,12,15,23):np.save('map%d_%s.npy'%(epoch,dt),G[1])
 with open('trials%d_%s.csv'%(seed,dt),'w') as file:
    out=csv.writer(file);out.writerow('seed cue step goal event none broad trace feedback frozen'.split());out.writerows(rows)
 print(seed,dt,flush=True)
if __name__=='__main__':
 with Pool(5) as pool:pool.map(run,[(i,.04) for i in range(12)]+[(i,.02) for i in range(2)])
