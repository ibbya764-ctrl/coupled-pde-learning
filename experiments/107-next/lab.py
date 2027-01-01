import numpy as np, csv,itertools
from multiprocessing import Pool
from source import waves
rngs=range(24)
worlds=list(itertools.product(range(2),range(3),range(2)))
train_ids=[j for j,v in enumerate(worlds) if sum(v)%2==0]
def low(u):
    return u.reshape(*u.shape[:-2],8,2,8,2).mean(axis=(-1,-3))
def up(h):return h.repeat(2,-2).repeat(2,-1)
def spatial(y):
    return [np.roll(y,1,k)+np.roll(y,-1,k)-2*y for k in (-1,-2)]
def make(rng,idx,count,length,noise=.012,variant='normal'):
    i,j,k=worlds[idx];r=[.94,.77][i]
    dx,dy=[(.19,.19),(.31,.085),(.085,.31)][j]
    x,y=waves(int(rng.integers(2**30)),.15,count,1,(1,5),2)[0].transpose(1,0,2,3)
    h=low(x);movie=[x,y]
    for _ in range(length-2):
        if variant=='offset':h=.55*h+.45*low(np.roll(y,1,-1))
        else:h=.65*h+.35*low(y)
        fx,fy=spatial(y)
        link=np.roll(up(h),-1,-1) if variant=='offset' else up(h)
        z=y+r*(y-x)+dx*fx+dy*fy-.15*k*(y-link)
        if variant=='nonlinear':z-=.035*np.tanh(y)
        movie.append(z);x,y=y,z
    u=np.stack(movie,1)
    return u+noise*rng.normal(size=u.shape),u
def library(x,y,h):
    # momentum, two axial stencils, coarse residual, restoring force, nonlinear and diagonal channels
    a,b=spatial(y)
    diag=sum(np.roll(y,(i,j),(-1,-2)) for i in (1,-1) for j in (1,-1))-4*y
    return np.stack([y-x,a,b,up(h)-y,-y,-np.tanh(y),diag],-1)
def states(f):
    h=low(f[:,0]);out=[]
    for y in f[:,1:].transpose(1,0,2,3):
        h=.65*h+.35*low(y);out.append(h)
    return np.stack(out,1)
def fit(f,mode='sparse'):
    u=f[:,1:-1]
    X=library(f[:,:-2],u,states(f)[:,:-1]).reshape(-1,7)
    Y=(f[:,2:]-u).ravel()
    if mode=='iso':
        X[:,1]+=X[:,2];indices=[0,1]
    elif mode=='fine':indices=[0,1,2,4,5,6]
    else:indices=list(range(7))
    while True:
        A=X[:,indices];z=np.linalg.solve(A.T@A+.0001*len(A)*np.eye(len(indices)),A.T@Y)
        if mode in ['dense','iso'] or min(abs(z))>.022 or len(indices)==1:break
        indices.pop(int(np.argmin(abs(z))))
    w=np.zeros(7);w[indices]=z
    if mode=='iso':w[2]=w[1]
    return w
def step(x,y,h,w,mode='normal'):
    if mode=='shift':use=np.roll(h,2,-1)
    elif mode=='instant':use=low(y)
    else:use=h
    a,b=spatial(y)
    z=y+w[...,0,None,None]*(y-x)+w[...,1,None,None]*a+w[...,2,None,None]*b+w[...,3,None,None]*(up(use)-y)
    if np.any(w[...,4:]):
        diag=sum(np.roll(y,(i,j),(-1,-2)) for i in (1,-1) for j in (1,-1))-4*y
        z+=-w[...,4,None,None]*y-w[...,5,None,None]*np.tanh(y)+w[...,6,None,None]*diag
    return z
def forecast(f,w,n=12,mode='normal'):
    x,y=f[:,-2],f[:,-1];h=states(f)[:,-1]
    for _ in range(n):
        x,y=y,step(x,y,h,w,mode)
        h=.65*h+.35*low(y)
    return y
def err(pred,truth):return np.linalg.norm(pred-truth)/np.linalg.norm(truth)
def replay(f,bank):
    # independent rollouts from first two observations only
    x,y=f[0,0],f[0,1];h=low(x)
    score=np.zeros(len(bank))
    for target in f[0,2:]:
        h=.65*h+.35*low(y)
        x,y=y,step(x,y,h,bank)
        score+=((y-target)**2).mean((-2,-1))
    return score
def assemble(bank):
    # remove duplicates within supplied functional partitions using a distance threshold
    atoms=[]
    for part in [bank[:,:1],bank[:,1:3],bank[:,3:]]:
        groups=[]
        for row in part:
            for group in groups:
                if np.linalg.norm(np.mean(group,0)-row)<.065:group.append(row);break
            else:groups.append([row])
        atoms.append([np.mean(g,0) for g in groups])
    return np.stack([np.concatenate(q) for q in itertools.product(*atoms)]),sum(x.size for group in atoms for x in group)
def run(seed):
    rng=np.random.default_rng(81000+seed)
    rows=[];coefs=[];mem=[];stored=[]
    for idx in train_ids:
        f,_=make(rng,idx,3,24)
        models={m:fit(f,m) for m in ['sparse','dense','fine','iso']}
        stored.append(models['sparse'])
        for name,w in models.items():coefs.append([seed,idx,name,*w])
        for variant in ['normal','offset','nonlinear']:
            t,u=make(rng,idx,4,16,variant=variant)
            for name,w in list(models.items())+[('shift',stored[-1]),('instant',stored[-1])]:
                pred=forecast(t[:,:4],w,mode=name)
                rows.append([seed,idx,worlds[idx][2],variant,name,err(pred,u[:,-1])])
    bank=np.stack(stored);parts,size=assemble(bank)
    for idx in range(12):
        for rep in range(3):
            t,u=make(rng,idx,1,17)
            f=t[:,:5]
            opts={'whole':bank[replay(f,bank).argmin()],'parts':parts[replay(f,parts).argmin()],'fresh':fit(f),'isotropic':fit(f,'iso')}
            for name,w in opts.items():
                mem.append([seed,idx,int(idx in train_ids),rep,name,size,len(parts),err(forecast(f,w),u[:,-1])])
    return rows,coefs,mem,parts
if __name__=='__main__':
 with Pool(6) as pool:results=pool.map(run,rngs)
 for i,name,head in [(0,'operators','seed scene coarse variant model error'),(1,'weights','seed scene model inertia dx dy slow restore tanh diag'),(2,'memory','seed scene familiar rep model size options error')]:
    with open(name+'.csv','w') as f:
        wr=csv.writer(f);wr.writerow(head.split());wr.writerows(sum([r[i] for r in results],[]))
 np.savez('procedures.npz',**{'run'+str(i):r[3] for i,r in enumerate(results)})
