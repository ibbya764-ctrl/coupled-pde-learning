from direct import *
def run(seed):
    rng=np.random.default_rng(10500000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=world(rng,P,Q,12,seed%2);v,u=world(rng,P,Q,12,seed%2)
    R,T=prepare(f,lambda m:evolve(m,400,.9))
    X,Y=examples(f,R,T);rows=[]
    for d in [0,.16]:
        w=plastic(X,Y,12,D=d)
        w=plastic(X,Y,2,mu=.06,D=d,w=w)
        for avg in [0,1]:
            W=w.mean((0,1)) if avg else w
            rows.append([seed,seed%2,d,avg,err(predict(v[:,:4],R,T,W),u[:,15])])
    return rows
if __name__=='__main__':write('baseline','seed diagonal diffusion averaged error',run)
