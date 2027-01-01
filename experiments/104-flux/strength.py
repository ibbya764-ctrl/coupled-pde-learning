from experiment import *
def mixed(g,models,gate=None):
    arr=list(g[:,:4].transpose(1,0,2,3))
    mem=[[[arr[0] for r in rates] for rates,m in model[1]] for mats,model in models]
    losses=contrast=0
    for j in range(1,15):
        x,y=arr[j-1:j+1];steps=[]
        for z,(mats,(w,ops)) in enumerate(models):
            terms=[y-x,*spatial(y),-y]
            for d,(rates,m) in enumerate(ops):
                h=y
                for i,r in enumerate(rates):
                    h=r*mem[z][d][i]+(1-r)*h;mem[z][d][i]=h
                terms.append(pool(h,mats[m]))
            steps.append(sum(c*v for c,v in zip(w,terms)))
        if j<3:
            losses=losses+(np.stack(steps)+y-arr[j+1])**2
            contrast=contrast+(steps[1]-steps[0])**2
        else:
            if gate is None:return losses,contrast
            arr.append(y+steps[0]+gate*(steps[1]-steps[0]))
    return arr[-1]
def trial(seed):
    rng=np.random.default_rng(966000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    bank=[fit(simulate(rng,P,Q,12,k)[0])[k] for k in (0,1)]
    x=np.indices((16,16))[1]
    rows=[]
    for name,k in [('off',0),('on',1),('half',(x<8)*1.),('stripe',(x%4<2)*1.),('weak',.3),('wave',.5+.45*np.sin(2*np.pi*x/16))]:
        g,u=simulate(rng,P,Q,12,k)
        loss,c=mixed(g[:,:4],bank)
        num=(loss[0]-loss[1]+c)/2
        def ratio(n,d):return np.clip(n/(d+1e-12),0,1)
        glob=ratio(num.sum((1,2),keepdims=True),c.sum((1,2),keepdims=True))
        raw=ratio(num,c)
        n=num.copy();d=c.copy()
        for _ in range(3):
            n+=.15*sum(spatial(n));d+=.15*sum(spatial(d))
        smooth=ratio(n,d)
        def score(z):return err(mixed(g[:,:4],bank,z),u[:,15])
        rows.append([seed,name,*map(score,[glob,raw,smooth,(raw>.5)*1.,(smooth>.5)*1.,k]),np.mean(abs(smooth-k))])
        if seed==0 and name in ['wave','stripe','half']:np.savez(name+'.npz',truth=k,estimate=smooth[0],raw=raw[0])
    return rows
if __name__=='__main__':
    with Pool(5) as p:res=p.map(trial,range(32))
    with open('strength.csv','w') as f:
        w=csv.writer(f);w.writerow('seed case global raw smooth binary binary_smooth supplied mae'.split())
        for rows in res:w.writerows(rows)
