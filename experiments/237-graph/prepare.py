from predict import *
def run(seed):
    z=np.load(f'mixed{seed}.npz')['z']
    M=relation(z[:-1],z[1:])
    F=np.zeros_like(M[0]);out=[];records=[]
    for t in range(len(M)-1):
        x,y=z[t:t+2]
        e=((action(F,x)-y)**2).sum(-1)/.14**2 if t else np.ones(len(x))
        e=smooth(e[None])[0];w=e**2/(e**2+.2**2)
        F+=relation(x[None],(y-action(F,x))[None],n=18)[0]
        out.append((1-w[:,None])*action(F,y)+w[:,None]*action(M[t],y))
        records.append(F.copy())
    return z,np.asarray(records),np.asarray(out)
from factor import run_field
from fresh_world import generate,dt,predict_rate,err,save
def prepare(seed):
    generate(seed)
    z,F,now=run(seed)
    np.savez(f'cache{seed}.npz',F=F,now=now)
if __name__=='__main__':
    with Pool(3) as pool:pool.map(prepare,range(1,17),chunksize=1)
