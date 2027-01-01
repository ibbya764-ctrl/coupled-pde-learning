from recall import *
def remember(z):
    M=relation(z[:-1],z[1:])
    F=np.zeros_like(M[0]);out={k:np.zeros_like(z[:-1]) for k in ['growing','limited','sparse','no_history']}
    records=[]
    for t in range(len(M)-1):
        x,y=z[t:t+2]
        F+=relation(x[None],(y-action(F,x))[None],n=18)[0]
        # feedback from previous prediction changes the strength of the fresh field
        e=((action(records[-1],x)-y)**2).sum(-1)/.14**2 if records else np.ones(len(x))
        e=smooth(e[None])[0]
        w=e**2/(e**2+.2**2)
        current=(1-w[:,None])*action(F,y)+w[:,None]*action(M[t],y)
        out['no_history'][t+1]=current
        if records:
            B=np.array(records)
            energy=((action(B,x)-y)**2).sum(-1)/.14**2
            for _ in range(4):energy=smooth(energy)
            strength=np.exp(-energy/.052)
            pred=action(B,y)
            for key,idx in [('growing',slice(None)),('limited',slice(-12,None)),('sparse',slice(2,None,4))]:
                s=strength[idx]
                out[key][t+1]=(current+(s[...,None]*pred[idx]).sum(0))/(1+s.sum(0)[:,None])
        else:
            for p in out.values():p[t+1]=current
        records.append(F.copy())
    return out
def evaluate_mem(seed):
    d=np.load(f'mixed{seed}.npz');z=d['z']
    out=remember(z)
    reg=d['region']
    age,visit,gap,ids=[d[k][:,reg] for k in ['age','visit','gap','ids']]
    assert np.all(gap[visit>1]>=3)
    np.savez_compressed(f"new{seed}.npz",**out)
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
    with open('consolidated.csv','w') as f:
        w=csv.writer(f);w.writerow('seed method category age error n'.split())
        for row in rows:w.writerows(row)
