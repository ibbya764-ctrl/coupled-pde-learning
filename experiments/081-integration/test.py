from source import *
from system import *
def cases(seed):
    for name,speed,band in [('familiar',1,(1,3.4)),('changed',1.5,(1,3.4)),('fine',1,(3.5,5.5))]:
        for noise in [0.,.02]:
            rng=np.random.default_rng(8800+seed)
            def sensors(f):
                e=rng.normal(size=f.shape)
                rng.normal(size=f.shape)
                return f+noise*e
            A=sensors(waves(9080+seed,.15,3,speed,band,70)[0])
            sensors(waves(9450+seed,.15,3,speed,band,45)[0])
            F=waves(75000+seed,.15,3,speed,band,45)[0]
            C=sensors(F)
            yield name,noise,A,C[:,:2],F[:,13]
def scene(rng,kind,n):
    y,x=np.indices((16,16))
    D=[np.full_like(x,.14,float),np.full_like(x,.32,float),np.where(x<8,.1,.35),np.where(((y-8)**2+(x-8)**2)<24,.34,.12)][kind]
    init=waves(int(rng.integers(2**30)),.15,1,1,(1,4),2)[0][0]
    u,v=init;arr=[u,v]
    for _ in range(n-2):
        u,v=v,2*v-u+D*lap(v)
        arr.append(v)
    return np.stack(arr)[None],D
def run(seed):
    rows=[];seq=[]
    for name,noise,A,C,t in cases(seed):
        for label,H,mix,adaptive in [('one',1,6,True),('local',4,0,False),('global',4,-1,False),('linear_heat',4,6,False),('field',4,6,True),('long',8,6,True)]:
            d=fit(A,H,mix,adaptive)
            rows.append([seed,name,noise,label,rel(roll(C,d),t),d.mean(),d.std()])
    for n in [10,20]:
        rng=np.random.default_rng(4321+seed)
        models={'one':Field(1,mode='none'),'global':Field(mix=-1,mode='none'),'local':Field(mix=0,mode='none'),'fresh':Field(mode='none'),'linear_heat':Field(adaptive=False,mode='none'),'memory':Field(),'frozen':Field(mode='frozen'),'gate':Field(mode='gate')}
        for ep,k in enumerate([0,2,1,3,1,2,0,3,2,1,0,3,1,3,0,2]):
            F,D=scene(rng,k,n+12)
            f=F[:,:n]+rng.normal(0,.035,F[:,:n].shape)
            for label,m in models.items():
                d,ix,new=m.see(f)
                pred=roll(f,d)
                seq.append([seed,n,ep,k,label,ix,int(new),len(m.archive),rel(pred,F[:,-1]),rel(d,D)])
                if seed==0 and ep==15 and n==10:np.savez('example_'+label+'.npz',d=d,D=D,pred=pred[0],target=F[0,-1])
            seq.append([seed,n,ep,k,'oracle',-1,0,0,rel(roll(f,D),F[:,-1]),0.])
    return rows,seq
if __name__=='__main__':
 with Pool(6) as pool:out=pool.map(run,range(12))
 for i,file,h in [(0,'waves','seed type noise model error mean_d sd_d'),(1,'sequence','seed visible episode type model slot new size error map_error')]:
    with open(file+'.csv','w') as f:
        w=csv.writer(f);w.writerow(h.split());w.writerows(sum([o[i] for o in out],[]))
