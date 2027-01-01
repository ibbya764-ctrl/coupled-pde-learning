from predict import *
def remember(z):
    # Independently infer each transition without mixing the time dimension.
    M=relation(z[:-1],z[1:])
    size=len(M)
    out={k:np.zeros_like(z[:-1]) for k in ['short','full','quarter','compressed','local','passive','fresh']}
    for t in range(size-1):
        x,y=z[t],z[t+1]
        # At t+1 the memories have seen transitions up to and including t.
        # Test every older field on the most recent observed input.
        old=M[:t]
        err=((action(old,x)-y)**2).sum(-1)/.14**2
        energy=err.copy()
        for _ in range(4 if t else 0):energy=smooth(energy)
        pred=action(old,y)
        now=action(M[t],y)
        out['fresh'][t+1]=now
        def read(name,e,p):
            strength=np.exp(-e/.052)
            # fallback activity on most recent field
            out[name][t+1]=(now+(strength[...,None]*p).sum(0))/(1+strength.sum(0)[:,None])
        read('short',energy[-12:],pred[-12:])
        read('full',energy,pred)
        read('local',err,pred)
        read('quarter',energy[2::4],pred[2::4])
        out['passive'][t+1]=(now+pred.sum(0))/(t+1)
        # Four-sample blocks consolidated into one field, weighted toward
        # observations consistent with the centre of each block.
        if t%4==0:
            if t==0:bank=M[:0]
            else:
                b=M[t-4:t];dist=((b-b.mean(0))**2).sum((-1,-2))
                w=np.exp(-dist/.22)
                avg=(b*w[...,None,None]).sum(0)/w.sum(0)[:,None,None]
                bank=np.concatenate([bank,avg[None]])
        E=((action(bank,x)-y)**2).sum(-1)/.14**2
        for _ in range(4 if len(bank) else 0):E=smooth(E)
        read('compressed',E,action(bank,y))
    return out
def evaluate_mem(seed):
    d=np.load(f'mixed{seed}.npz');z=d['z']
    out=remember(z)
    reg=d['region']
    age,visit,gap,ids=[d[k][:,reg] for k in ['age','visit','gap','ids']]
    assert np.all(gap[visit>1]>=3)
    recent=np.load(f'prediction{seed}.npz')['P']
    assert np.allclose(out['fresh'],recent[2])
    out.update(fast=recent[0],multiscale=recent[1],blend=.5*(recent[0]+recent[2]))
    np.savez_compressed(f'archive{seed}.npz',full=out['full'],short=out['short'],compressed=out['compressed'])
    masks={'all':ids>=0,'initial':(visit==1)&(ids<6),'novel':ids>=6,'repeat':visit>1,'second':visit==2,'long':gap>=6}
    rows=[]
    for name,P in out.items():
        a=((P-z[1:])**2).sum(-1);b=(z[1:]**2).sum(-1)
        for label,mask in masks.items():
            mask=mask.copy();mask[:1]=False
            for k in [-1,0,1,2,3,4,5]:
                g=mask if k<0 else mask&(age==k)
                if g.any():rows.append([seed,name,label,k,np.sqrt(a[g].sum()/b[g].sum()),g.sum()])
    return rows
if __name__=='__main__':
    with Pool(3) as pool:rows=pool.map(evaluate_mem,range(1,17))
    with open('memory.csv','w') as f:
        w=csv.writer(f);w.writerow('seed method category age error n'.split())
        for row in rows:w.writerows(row)
