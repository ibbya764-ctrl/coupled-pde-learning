from bridges import *
def choose(hidden,ix,M,routes,key,tie):
    unknown=hidden.copy()
    for k in range(12):
        I,W=observed(unknown,ix,M)
        J,F=complete(I,W,routes)
        score=tie[k]*.01
        incident=(J>=0).sum(0)+np.bincount(J[J>=0],minlength=256)
        score+=(J<0)*10
        if key=='boundary':score+=incident[None,:]
        if key=='interior':score-=incident[None,:]
        pos=np.argmax(np.where(unknown,score,-np.inf))
        unknown.ravel()[pos]=False
    return complete(*observed(unknown,ix,M),routes)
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
            tie=r.random((12,2,256))
            variants={k:choose(hide,ix,M,routes,k,tie) for k in ["unsupported","boundary","interior"]}
            variants["random"]=complete(*observed(hide&~options(I,W,routes,12,tie[0])["random"],ix,M),routes)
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
if __name__=='__main__':save(run,'active','seed kind mask method error hidden recovered wrong words map_difference')
