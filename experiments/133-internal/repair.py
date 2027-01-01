from experiment import *
def test(seed):
    r,enc,dec=setup(seed+10000);rows=[]
    Q=enc(family(r,64,'new').reshape(8,8,2,2))
    A=family(r,64,'new').reshape(8,8,2,2)
    bad=np.linalg.cond(A)>4;A[bad]=rot(r.uniform(-3,3,bad.sum()))
    S=A.copy();S[...,1,:]=S[...,0,:]*.6
    matrices=[A,A*np.array([[-1],[1]]),S]
    codes=[enc(m) for m in matrices]
    W=train(r,enc,'rich');I=np.eye(2)
    # Novel experiments are paired random unit directions rescaled to norm sqrt(2).
    U=r.normal(size=(2,512,4));U=U*np.sqrt(2)/norm(U)[...,None]
    F=feat(U[0],U[1],'pairs')
    # Simulator responses for each possible query. Only queried rows enter learning.
    Y=enc(dec(U[1])@dec(U[0]))
    init=enc(family(r,4096,'rich'))
    G=feat(init,init[r.permutation(len(init))],'pairs')
    base=(G.T@G)/len(G)
    for strategy in ['random','coverage','disagreement']:
        w=W.reshape(64,16,4).copy();avail=np.ones(512,bool);C=base.copy()
        for t in range(65):
            if t in [0,4,16,64]:
                local=w.reshape(W.shape);e=neutral(local,Q)
                for name,X,x in zip(['regular','mirror','singular'],matrices,codes):
                    L=linear(local,x);target=np.tile(e,2)
                    u=settle(L,target)
                    imagined=norm((L@u[...,None])[...,0]-target)/2
                    Z=dec(u)
                    true=np.sqrt((((Z@X-I)**2+(X@Z-I)**2).sum((-1,-2)))/4)
                    rows.append([seed,strategy,t,name,true.mean(),(true<.05).mean(),((imagined<.05)&(true>=.05)).mean()])
            if t==64:break
            if strategy=='random':i=t
            elif strategy=='coverage':
                scores=((F@C)*F).sum(1)
                i=np.argmin(np.where(avail,scores,np.inf))
            else:
                # Local disagreement across the learned maps
                score=np.var(F@w,axis=0).sum(1)
                i=np.argmax(np.where(avail,score,-1))
            avail[i]=False
            f=F[i]
            C+=.1*np.outer(f,f)
            e=Y[i]-np.einsum('ijk,j->ik',w,f)
            w+=.85*f[None,:,None]*e[:,None,:]/(.001+f@f)
            w=diffuse(w.reshape(8,8,16,4)).reshape(64,16,4)
    return rows
if __name__=='__main__':save(test,'repair','seed method budget case error success false_accept')
