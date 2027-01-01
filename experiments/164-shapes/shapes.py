from learn import *
from scipy.spatial import cKDTree
from scipy.linalg import eigh
from scipy.spatial.distance import cdist
def world(r,kind,n):
    t=r.uniform(-1,1,(n,16))
    if kind=='curve':return 1+.33*t,.42*t*t-.21
    radius=np.sqrt(r.random(t.shape)) if kind=='disk' else 1
    t*=np.pi*({'arc':.8,'gap':.98}.get(kind,1))
    return 1+.33*radius*np.cos(t),.23*radius*np.sin(t)
def tangent(points,query,k=28):
    local=points[cKDTree(points).query(query,k=k)[1]]
    center=local.mean(1)
    d=local-center[:,None]
    val,vec=np.linalg.eigh(d.transpose(0,2,1)@d)
    normal=vec[:,:,0]
    delta=((query-center)*normal).sum(-1)
    return query-delta[:,None]*normal,val[:,0]/val.sum(-1),abs(delta)
def structure(p):
    thin=np.median(tangent(p,p)[1])
    dist=cdist(p,p)
    scale=np.partition(dist,14,axis=1)[:,14]
    A=np.exp(-dist**2/(scale[:,None]*scale[None,:]))
    norm=A.sum(1)**-.5
    L=np.eye(len(p))-norm[:,None]*A*norm[None,:]
    vals,vec=eigh(L,subset_by_index=[0,3])
    ratio=vals[2]/vals[1]
    label='area' if thin>.15 else ('closed' if ratio<2 else 'open')
    return thin,ratio,label,vec[:,1:3]*norm[:,None]
def run(seed):
    r=np.random.default_rng(890000+seed)
    m=np.load('model%d.npz'%seed)
    w,B=m['w'],m['B']
    geo=[];errors=[];fig={}
    for kind in ['curve','arc','loop','disk','gap']:
        x,y,*_=sample(r,*world(r,kind,24))
        p=infer(x,y,w,B,8).mean(2).reshape(-1,2)
        thin,ratio,label,v=structure(p)
        geo.append([seed,kind,thin,ratio,label])
        fig[kind]=p;fig[kind+'eig']=v
        if kind=='gap':continue
        for cond in ['clean','noise','shift']:
            c,d=world(r,'disk' if cond=='shift' else kind,16)
            x,y,a,b,U,V=sample(r,c,d,.003 if cond=='clean' else .035)
            raw=infer(x,y,w,B,8)
            avg=raw.mean(2,keepdims=True)
            z=avg.reshape(-1,2)
            new,_,delta=tangent(p,z)
            gate=(delta<.045)&(label!='area')
            variants={'field':raw,'average':avg,'project':new.reshape(avg.shape),'gated':np.where(gate[:,None],new,z).reshape(avg.shape),'pooled':infer(x,y,w,B,-1)}
            for method,q in variants.items():
                u,vv=forecast(a,b,w+q@B)
                loss=np.sqrt(((u-U)**2+(vv-V)**2).sum((1,2))/(U**2+V**2).sum((1,2)))
                errors.append([seed,kind,cond,method,loss.mean(),gate.mean()])
    if seed==1:np.savez('example.npz',**fig)
    return geo,errors
if __name__=='__main__':
    with Pool(3) as pool:out=pool.map(run,range(1,17))
    for i,(path,header) in enumerate([('geometry','seed kind thickness ratio label'),('errors','seed kind condition method error accepted')]):
        with open(path+'.csv','w') as f:
            writer=csv.writer(f);writer.writerow(header.split())
            for res in out:writer.writerows(res[i])
