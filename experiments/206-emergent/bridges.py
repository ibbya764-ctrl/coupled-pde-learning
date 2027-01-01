from links import *
from itertools import product
def extend(I,W):
    rev=np.full_like(I,-1);back=np.zeros_like(W)
    for a in range(2):
        ok=I[a]>=0
        assert len(np.unique(I[a,ok]))==sum(ok)
        rev[a,I[a,ok]]=np.where(ok)[0]
        back[a,I[a,ok]]=W[a,ok].transpose(0,2,1)
    return np.concatenate([I,rev]),np.concatenate([W,back])
def trace(I,W,word):
    j=np.arange(I.shape[1]);F=np.broadcast_to(np.eye(2),W.shape[1:])
    for k in word:
        F=F@W[k,j]
        j=np.where(j>=0,I[k,j],-1)
    return j,F
def discover(I,W):
    L,U=extend(I,W)
    routes=[[],[]]
    for word in product(range(4),repeat=3):
        if any((a+2)%4==b for a,b in zip(word,word[1:])):continue
        j,_=trace(L,U,word)
        for a in range(2):
            ok=(j>=0)&(I[a]>=0)
            if ok.sum()>=32 and np.mean(j[ok]==I[a,ok])>.98:routes[a].append(word)
    return routes
def proposals(I,W,routes):
    L,U=extend(I,W)
    src=np.full_like(I,-1);mat=np.zeros_like(W);n=np.zeros_like(I)
    spread=np.zeros_like(I,float)
    for a in range(2):
        for word in routes[a]:
            j,F=trace(L,U,word);ok=j>=0
            dup=ok&(n[a]>0)
            if dup.any():
                assert np.all(src[a,dup]==j[dup])
                spread[a,dup]=np.linalg.norm(F[dup]-mat[a,dup],axis=(1,2))
            src[a,ok]=j[ok];mat[a,ok]+=F[ok];n[a,ok]+=1
    return src,mat/np.maximum(n,1)[...,None,None],n,spread
def complete(I,W,routes):
    I=I.copy();W=W.copy()
    for k in range(512):
        J,F,n,_=proposals(I,W,routes);ok=(I<0)&(n>0)
        if not ok.any():break
        I[ok]=J[ok];W[ok]=F[ok]
    return I,W
def observed(hidden,ix,M):
    return np.where(hidden,-1,ix),np.where(hidden[...,None,None],0.,M)
def options(I,W,routes,budget,tie):
    j,f,n,spread=proposals(I,W,routes)
    results={}
    for name,s in [('random',0*tie),('disagree',spread),('coverage',2-n),('combined',3*(n==0)+spread)]:
        ids=np.argsort(np.where(I<0,s+1e-8*tie,-np.inf).ravel())[::-1][:budget]
        q=np.zeros(I.shape,bool);q.ravel()[ids]=True
        assert np.all(I[q]<0)
        results[name]=q
    return results
def run(seed):
    r=np.random.default_rng(2060000+seed)
    data=np.load('data%d.npz'%seed);m=np.load('model%d.npz'%seed)
    masks=[r.random((2,16,16))<.15,np.zeros((2,16,16),bool)]
    masks[1][:,:6,:6]=True
    masks[1]=np.roll(masks[1],tuple(r.integers(16,size=2)),(1,2))
    out=[]
    for kind in ['flat','curved','rough']:
        d=data if kind=='curved' else np.load(kind+'%d.npz'%seed)
        net=np.load('cache%d%s.npz'%(seed,kind));ix,M,P=net['ix'],net['W'],net['perm']
        inv=np.argsort(P);Z=data['N'][-1].reshape(256,2)[P]
        truth=np.stack([inv[np.roll(np.arange(256).reshape(16,16),1,j).ravel()[P]] for j in range(2)])
        assert np.array_equal(truth,ix)
        tests=[]
        for route in [[0]*4+[1]*4,[1]*4+[0]*4,[0,1]*4]:
            goal=path(d['M'],data['X'][-1],route)
            _,_,A,B,U,V=sample(r,1+goal[...,0],goal[...,1],0.)
            tests.append((route,A[1],B[1],np.stack([U,V])))
        for label,mask in zip(['scatter','block'],masks):
            hide=mask.reshape(2,256)[:,P]
            I,W=observed(hide,ix,M)
            routes=discover(I,W)
            variants={'empty':(I,W),'repair':complete(I,W,routes),'all':(ix,M)}
            for name,q in options(I,W,routes,12,r.random(I.shape)).items():
                variants[name]=complete(*observed(hide&~q,ix,M),routes)
            if seed==1 and kind=='curved':np.savez(label+'.npz',hide=hide,P=P,**{k:v[0] for k,v in variants.items()})
            for name,(J,F) in variants.items():
                score=[]
                for route,A,B,target in tests:
                    z=Z.copy()
                    for a in route:z=apply(F[a],z[J[a]])
                    w=m['w']+((z[inv].reshape(16,16,2)+data['origin'])@m['B'])[:,:,None,:]
                    u,v=rollout(A,B,w)
                    score.append(rel(np.stack([u,v]),target))
                out.append([seed,kind,label,name,np.mean(score),hide.sum(),((J==truth)&hide).sum(),((J>=0)&(J!=truth)).sum(),sum(map(len,routes)),rel(F[hide],M[hide])])
    return out
if __name__=='__main__':save(run,'bridges','seed kind mask method error hidden recovered wrong words map_difference')
