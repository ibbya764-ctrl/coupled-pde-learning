from second import *
def run_final(seed):
    rng=np.random.default_rng(seed+735000);tr,P=geometry(rng)
    Q=projector(((tr//8)//2)*4+(tr%8)//2)
    I=np.eye(256);rows=[]
    for condition,noise,k,base in [('standard',.006,1,1),('absent',.006,0,1),('noisier',.012,1,1),('other_rate',.006,1,1.35)]:
        f,_=simulate(rng,P,Q,12,k,base,noise)
        R=alt(f,.25,1);T=resolve(f,R,cut=.65,sm=0)
        if seed==0 and condition=='standard':np.savez('example.npz',P=P,Q=Q,R=R,T=T)
        options=[('one',[I,R],2),('shallow',[I,R,T],1),('two',[I,R,T],2),('known',[I,P,Q],2),('shift',[I,R,np.roll(T,(5,5),(0,1))],2)]
        models={name:(mats,build(f,mats,depth)) for name,mats,depth in options}
        for dt in ([1.,.5,2.] if condition=='standard' else [1.]):
            g,u=simulate(rng,P,Q,4,k,dt*base,noise)
            for name,(mats,model) in models.items():
                for adjust in ([0,1] if dt!=1. else [0]):
                    pred=rollout(g,mats,model,dt if adjust else 1.)
                    rows.append([seed,condition,name,dt,adjust,fscore(R,P),fscore(T,Q),any(m==2 for r,m in model[1]),any(len(r)==2 for r,m in model[1]),err(pred,u[:,15])])
    return rows
if __name__=='__main__':
 with Pool(6) as p:save('finaltest','seed condition method dt adjust child_f1 parent_f1 second_used deep_used error',sum(p.map(run_final,rngs),[]),5)
