from tune import *
def exp(seed):
    rng=np.random.default_rng(seed+245000);tr,P=geometry(rng)
    group=((tr//8)//2)*4+(tr%8)//2;Q=projector(group)
    rows=[];I=np.eye(256)
    for k in [1,0]:
        f,_=simulate(rng,P,Q,12,k)
        R=alt(f,.25,1);T=parent(f,R)
        if seed==0 and k:np.savez('validation.npz',P=P,Q=Q,R=R,T=T,tr=tr,group=group)
        models={}
        for name,mats,depth in [('one',[I,R],2),('shallow',[I,R,T],1),('two',[I,R,T],2),('known',[I,P,Q],2),('shuffled',[I,R,np.roll(T,(5,5),(0,1))],2)]:
            models[name]=(mats,build(f,mats,depth))
        for dt in ([1.,.5,2.] if k else [1.]):
            g,u=simulate(rng,P,Q,4,k,dt)
            for name,(mats,model) in models.items():
                for adjust in ([0,1] if dt!=1 else [0]):
                    pred=rollout(g,mats,model,dt if adjust else 1.)
                    rows.append([seed,k,name,dt,adjust,fscore(R,P),fscore(T,Q),any(m==2 for r,m in model[1]),any(len(r)==2 for r,m in model[1]),err(pred,u[:,15])])
    return rows
if __name__=='__main__':
 with Pool(6) as p:save('validation','seed active method dt adjust child_f1 parent_f1 second_used deep_used error',sum(p.map(exp,rngs),[]),5)
