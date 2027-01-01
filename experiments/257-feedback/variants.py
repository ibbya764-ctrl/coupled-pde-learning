from feedback import *
# Conductance from direct parameter distance and a same-rule control
def distance(seed,kind,temp):
    F=np.zeros((256,16,16));rows=[]
    for phase,(X,Y,U,V,b) in enumerate(world(seed,kind)):
        for t in range(81):
            if t in [8,16,32,80]:rows.append((seed,kind,temp,phase,t,err(U@F,V)))
            if t==80:break
            c=np.array([np.exp(-((F[k]-F)**2).sum((1,2))/temp) for k in dst])
            x=X[:,t];e=Y[:,t]-predict(x,F)
            F+=.85*x[:,:,None]*e[:,None,:]/(1+(x*x).sum(1)[:,None,None])
            F+=.14*flux(F,c)
    return rows
def trial(seed):
    return [r for kind in ['bands','patches','uniform'] for temp in [.12,.25,.5,1,2,3,4,6,10,20] for r in distance(seed,kind,temp)]
if __name__=='__main__':
    with Pool(4) as p:out=p.map(trial,range(11,27),chunksize=1)
    with open('distance.csv','w') as f:
        w=csv.writer(f);w.writerow('seed kind temp phase t error'.split())
        for v in out:w.writerows(v)
