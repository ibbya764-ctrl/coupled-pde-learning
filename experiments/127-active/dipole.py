from ring import *
from itertools import combinations
def probe(edges):
    U=np.eye(N);out=[]
    for t in range(1,65):
        f=.23*edges*(np.roll(U,-1,axis=1)-U)
        U+=f-np.roll(f,1,axis=1)
        if t in [8,16,48,64]:out.append(U.copy())
    return np.stack(out)
def make(*defects):
    e=np.ones(N)
    for i,w in defects:e[i]=w
    return probe(e)
def norm(logp):
    p=np.exp(logp-logp.max());return p/p.sum()
def run(seed):
    rng=np.random.default_rng(7290000+seed);rows=[]
    for rep in range(8):
        seen=np.ones(N,bool);seen[rng.choice(N,49,replace=False)]=False
        cuts=np.flatnonzero(~seen&~np.roll(seen,-1))
        assert len(cuts)>=2
        pairs=list(combinations(cuts,2))
        # Visible sites immediately outside each hidden run
        left=[];right=[]
        for e in cuts:
            l,r=e,e+1
            while not seen[l%N]:l-=1
            while not seen[r%N]:r+=1
            left.append(l%N);right.append(r%N)
        def read(U,i=0):
            ids=(np.flatnonzero(seen)-i)%N
            l=(np.array(left)-i)%N;r=(np.array(right)-i)%N
            dip=.5*(U[:3,l,l]+U[:3,r,r]-2*U[:3,l,r])
            return np.r_[U[:3,ids,ids].ravel(),dip.ravel(),U[3,l,r]]
        bank=[[read(base)],[read(cut,j) for j in cuts],[read(weak,j) for j in cuts],
              [read(double[k-j],j) for j,k in pairs],[read(U,j) for U in extra for j in cuts]]
        H=np.vstack(bank);types=np.repeat(np.arange(5),list(map(len,bank)))
        prior=np.concatenate([np.full(len(b),.2/len(b)) for b in bank])
        j=rng.choice(cuts)
        noise=.006*rng.normal(size=(24,H.shape[1]))
        for case in range(6):
            if case<4:truth=bank[case][rng.integers(len(bank[case]))];strength=[1,0,.25,0][case]
            else:
                strength=rng.uniform(*([.37,.63] if case==4 else [.75,.9]))
                truth=read(make((0,strength)),j)
            for strategy in ['return','dipole']:
                stop=3*seen.sum() if strategy=='return' else H.shape[1]-len(cuts)
                X=H[:,:stop];X2=X*X
                logp=np.log(prior);p=prior.copy()
                for t in range(24):
                    # Repetition is allowed, with fresh measurement noise.
                    score=p@X2-(p@X)**2
                    a=score.argmax()
                    logp-=.5*((X[:,a]-truth[a]-noise[t,a])/.006)**2
                    p=norm(logp)
                    if t in [15,23]:
                        old=p.copy();old[types==4]=0;old/=old.sum()
                        probs=np.bincount(types,weights=p)
                        check=H[:,-len(cuts):];ref=truth[-len(cuts):]
                        loss=lambda b:np.sqrt(np.mean((b@check-ref)**2))
                        rows.append([seed,rep,case,strategy,t+1,strength,probs[4],int(probs[4]>.5),loss(old),loss(p),loss(p if probs[4]>.5 else old)])
    return rows
if __name__=='__main__':
    base=make();cut=make((0,0));weak=make((0,.25))
    extra=[make((0,v)) for v in [.1,.15,.35,.45,.55,.65,.75,.85,.95]]
    double={j:make((0,0),(j,0)) for j in range(1,N)}
    with Pool(4) as pool:res=pool.map(run,range(32))
    with open('dipole.csv','w') as f:
        w=csv.writer(f);w.writerow('seed rep case method budget strength pnew flag old expanded gated'.split())
        for a in res:w.writerows(a)
