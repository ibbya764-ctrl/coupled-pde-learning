from repair import *
from audit import read
def choose(seed):
    data=np.load('data%d.npz'%seed);N=data['N'][:-1]
    r=np.random.default_rng(2020000+seed)
    mask=(r.random((2,16,16,1,1))>.15).astype(float)
    block=np.ones_like(mask);block[:,:6,:6]=0
    block=np.roll(block,tuple(r.integers(16,size=2)),(1,2))
    H=(np.random.default_rng(2030000+seed).random(mask.shape)<.08)*mask
    out=[]
    for kind in ['flat','curved','rough']:
        d=data if kind=='curved' else np.load(kind+'%d.npz'%seed)
        M=d['M'];Y=d['Y']
        # Two physical worlds with identical observed edges and distinct hidden ones.
        inside=(block[0,:,:,0,0]==0)
        inner=inside & np.roll(inside,1,0) & np.roll(inside,1,1)
        angle=np.random.default_rng(2040000+seed).uniform(-np.pi,np.pi,inner.shape)*inner
        alt=change(M,rot(angle))
        delta=abs(block*(alt-M)).max()
        diff=rel((1-block)*alt,(1-block)*M)
        assert delta<1e-12
        # Temporarily hide 8 percent of available links. Evaluate only on those.
        visible=mask-H
        obs=np.stack([np.roll(visible[j],1,j) for j in [0,1]])[...,0]
        F=scaled(N,Y*obs)
        candidates=[relax(F,1-visible,120),smooth(F,visible)]
        losses=[]
        for L in candidates:
            yh=np.stack([np.stack([step(L,z,j) for j in [0,1]]) for z in N])
            val=np.stack([np.roll(H[j],1,j) for j in [0,1]])[...,0]
            losses.append(rel(val*yh,val*Y))
        out.append([seed,kind,*losses,'aligned' if losses[1]<losses[0] else 'equal',delta,diff])
    return out
if __name__=='__main__':save(choose,'choices','seed kind equal aligned chosen visible_difference hidden_difference')
