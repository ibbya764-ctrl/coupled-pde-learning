from geometry import *
from dimension import world as original
def batches(seed):
    label=original(seed)[0]
    sensor=np.linalg.qr(np.random.default_rng(249000+seed).normal(size=(16,16)))[0]
    rng=np.random.default_rng(253000+seed)
    coord=np.arange(8)*np.pi/4
    def pair(count):
        a,b,c=rng.uniform(-np.pi,np.pi,(3,256,count,1))
        amp=rng.uniform(-np.sqrt(3),np.sqrt(3),(256,count,1))
        radius=np.sqrt(2*rng.random((256,count,1)))
        tag=label[:,None,None]
        def at(t):
            right=np.cos(coord-t+a)
            right=np.where(tag==0,amp*np.cos(coord-t)/np.sqrt(2),right)
            right=np.where(tag==2,radius*right,right)
            right+=np.where(tag==3,np.cos(2*(coord-t+a)),0)
            right+=np.where(tag==5,np.cos(2*(coord-t)+c),0)
            left=np.where(tag>=4,np.cos(coord+t+b),0)
            return np.concatenate([right+left,right-left],-1)*.5@sensor
        def component(direction):
            co=rng.normal(0,1.35,(256,count,2))
            def at(t):
                basis=np.stack([np.cos(3*(coord-direction*t)),np.sin(3*(coord-direction*t))])/np.sqrt(8)
                f=co@basis
                return np.concatenate([f,direction*f],-1)@sensor
            return at
        forward=component(1)
        X=at(0)+forward(0)+component(-1)(0)
        Y=at(.83)+forward(.83)
        def noise(a):return a+rng.normal(0,.025,a.shape)
        return noise(X),noise(Y+component(-1)(.83)),Y,at(.83),forward(.83)
    return pair(96),pair(128)
def run(seed):
    d=np.load(f'params{seed}.npz')
    F=d['A']@d['B'];G=metric(F);frozen=filter_g(G)
    eig,Q=np.linalg.eigh(G)
    hard=(Q*(eig>.04)[:,None,:])@Q.transpose(0,2,1)
    (x,y,*_), (X,_,T,old,new)=batches(seed)
    sensors=np.linalg.qr(np.random.default_rng(249000+seed).normal(size=(16,16)))[0]
    # Orthogonal projector for scoring the newly predictable output only.
    j=np.arange(8)*np.pi/4
    f=np.stack([np.cos(3*j),np.sin(3*j)])/np.sqrt(8)
    R=np.concatenate([f,f],1)@sensors;P=R.T@R
    assert np.allclose(T@P,new)
    rows=[]
    local=metric(F,0)
    for t in range(97):
        if t in (0,1,2,4,8,16,32,64,96):
            H=filter_g(G)
            for name,M in [('ungated',F),('adaptive',H@F),('instant',filter_g(F@F.transpose(0,2,1))@F),('temporal',filter_g(local)@F),('frozen',frozen@F),('hard',hard@F)]:
                p=X@M
                rows.append([seed,t,name,err(p,T),err(p@P,new),err(p-p@P,old)])
        if t==96:break
        a=x[:,t];b=y[:,t]
        E=b-(a[:,None,:]@F)[:,0]
        update=a[:,:,None]*E[:,None,:]/(1+(a*a).sum(1)[:,None,None])
        for _ in range(3):update+=.18*lap(update[None])[0]
        F+=.65*update
        local+=.25*(F@F.transpose(0,2,1)-local)
        G+=.25*(F@F.transpose(0,2,1)-G)+.08*lap(G[None])[0]
    return rows
if __name__=='__main__':
    with Pool(3) as pool:rows=pool.map(run,range(49,65),chunksize=1)
    with open('ablation.csv','w') as f:
        w=csv.writer(f);w.writerow('seed step method total new remaining'.split())
        for r in rows:w.writerows(r)
