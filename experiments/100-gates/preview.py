from experiment import *
def mixed(g,models,gate=None):
    arr=list(g[:,:4].transpose(1,0,2,3))
    mem=[[[arr[0] for r in rates] for rates,m in model[1]] for mats,model in models]
    losses=0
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
        else:
            if gate is None:return losses
            arr.append(y+steps[0]+gate*(steps[1]-steps[0]))
    return arr[-1]
def trial(seed):
    rng=np.random.default_rng(943000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    bank=[fit(simulate(rng,P,Q,12,k)[0])[k] for k in (0,1)]
    mask=(np.indices((16,16))[1]<8).astype(float)
    rows=[]
    for name,k in [('off',0),('on',1),('half',mask),('stripe',np.tile([0.,0.,1.,1.],(16,4))),('weak',.3)]:
        g,u=simulate(rng,P,Q,12,k)
        a,b=predict(g,bank)
        loss=mixed(g[:,:4],bank)
        glob=(loss[1].sum((1,2))<loss[0].sum((1,2)))[:,None,None].astype(float)
        raw=(loss[1]<loss[0]).astype(float)
        for _ in range(3):loss+=.15*sum(spatial(loss))
        field=(loss[1]<loss[0]).astype(float)
        if seed==0:
            for i,ref in enumerate([a,b]):assert np.allclose(mixed(g[:,:4],bank,i),ref)
        def score(x):return err(x,u[:,15])
        rows.append([seed,name,glob.mean(),np.mean(field==k) if name!='weak' else -1,*map(score,[a,b,a+glob*(b-a),a+field*(b-a),mixed(g[:,:4],bank,raw),mixed(g[:,:4],bank,field),mixed(g[:,:4],bank,k)])])
    return rows
if __name__=='__main__':
    with Pool(5) as p:res=p.map(trial,range(32))
    with open('preview.csv','w') as f:
        w=csv.writer(f);w.writerow('seed case global_on accuracy one two global output raw inside supplied'.split())
        for rows in res:w.writerows(rows)
