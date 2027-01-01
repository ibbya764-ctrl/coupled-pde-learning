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
