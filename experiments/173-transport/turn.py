from flow import *
def measure(p):
    a=p.reshape(-1,128,2).mean(0)
    # Find an axis of time reflection without knowing the starting offset.
    k=np.arange(1,64)
    j=np.arange(64)[:,None]
    asym=((a[(j+k)%128]-a[(j-k)%128])**2).mean((1,2))
    i=np.argmin(asym)
    dist=np.linalg.norm(a[i]-a[i+64])
    b=np.roll(a,-2,0)-np.roll(a,2,0)
    scale=np.linalg.norm(b,axis=1).mean()/4
    return dist/scale,i
def turns(seed):
    r=np.random.default_rng(1760000+seed);m=np.load('model%d.npz'%seed)
    rows=[]
    for noise in [.003,.035]:
        for gap in [0,.005,.02,.05]:
            for trial in range(8):
                phase=r.uniform(-np.pi,np.pi)
                offset=r.integers(128)
                idx=64-abs((np.arange(128*8)+offset)%128-64)
                t=phase+idx*np.pi/32*(1-gap)
                p=observe(r,m,t,0,noise)
                for reps in [1,2,4,8]:
                    v,j=measure(p[:128*reps])
                    rows.append([seed,noise,gap,trial,reps,v,int(v<.65),int((j+offset)%64==0)])
    return rows
if __name__=='__main__':save(turns,'turns','seed noise gap trial reps distance closed aligned')
