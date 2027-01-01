from direct import *
def block_solve(*args,**kwargs):raise RuntimeError("unexpected direct solve")
def fit_field(f,R,T):
    X,Y=examples(f,R,T)
    Z=np.concatenate([X,Y[...,None]],-1).reshape(-1,256,13)
    C=diffuse(np.einsum('tij,tik->ijk',Z,Z),32)
    return evolve(C,200,.85).reshape(16,16,12)
def run_stream(seed):
    np.linalg.solve=block_solve
    rng=np.random.default_rng(2880000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=world(rng,P,Q,12,0)
    R,T=prepare(f,evolve)
    X,Y=examples(f,R,T)
    initial=plastic(X,Y,2,mu=.06,w=plastic(X,Y,12))
    bank=[initial];recent=initial;rows=[]
    for block,mode in enumerate([0,1,0,1]):
        movies,u=world(rng,P,Q,8,mode)
        for i in range(8):
            v=movies[i:i+1];prefix=v[:,:4]
            x,y=examples(prefix,R,T)
            weights=np.stack([recent,*bank])
            loss=((np.einsum('tijk,mijk->mtij',x[0],weights)-y[0])**2).sum(1)
            index=loss.sum((1,2)).argmin()
            score=diffuse(loss.reshape(len(weights),256).T,16).T.reshape(loss.shape)
            winners=score.argmin(0)
            local=weights[winners,ids//16,ids%16]
            packed=np.stack([w.mean((0,1)) for w in weights])
            pidx=(((np.einsum('tijk,mk->mtij',x[0],packed)-y[0])**2).sum((1,2,3))).argmin()
            opts=np.stack([recent,weights[index],local,np.broadcast_to(packed[pidx],local.shape)])
            pred=predict(np.repeat(prefix,4,axis=0),R,T,opts)
            outcomes=[err(z,u[i,15]) for z in pred]
            surprise=err(pred[1],v[0,15])>.25
            rows.append([seed,block,i,len(bank),index,surprise,*outcomes])
            recent=fit_field(v,R,T)
            if surprise:bank.append(recent)
    return rows
if __name__=='__main__':write('recall','seed block i size choice surprise recent archive local packed',run_stream)
