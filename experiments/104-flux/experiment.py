from second import *
import csv
def fit(f):
    R=alt(f,.25,1);T=resolve(f,R,cut=.65,sm=0)
    mats=[np.eye(256),R,T]
    return [(mats[:i],build(f,mats[:i],2)) for i in [2,3]]
def predict(g,models):
    return [rollout(g[:,:4],m,w) for m,w in models]
def update(state,a,b,y,D=.15):
    # error energies diffuse separately, so tiny differences near nodes have little influence
    s=.6*state+.4*np.stack([(a-y)**2,(b-y)**2])
    for _ in range(3):s=s+D*sum(spatial(s))
    return s
def gates(s):
    a,b=s
    return [float(b.sum()<.9*a.sum()),(b<.9*a).astype(float),np.clip((a-b)/(a+b+1e-12)*2,0,1)]
def run(seed):
    rng=np.random.default_rng(861000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    rows=[];timeline=[];bank=[]
    mask=(np.indices((16,16))[1]<8).astype(float)
    for name,k,sigma in [('off',0,.006),('on',1,.006),('weak',.3,.006),('noise',1,.012),('half',mask,.006)]:
        f,_=simulate(rng,P,Q,12,k,noise=sigma)
        models=fit(f);used=any(m==2 for r,m in models[1][1][1])
        if name in ['off','on']:bank.append(models[len(bank)])
        g,u=simulate(rng,P,Q,16,k,noise=sigma)
        a,b=predict(g,models);state=raw=0
        for i in range(8):
            state=update(state,a[i],b[i],g[i,15])
            raw=update(raw,a[i],b[i],g[i,15],0)
        glob,loc,soft=gates(state);direct=gates(raw)[1]
        def score(x):return err((a+x*(b-a))[8:],u[8:,15])
        rows.append([seed,name,int(used),glob,loc.mean(),direct.mean(),*[score(x) for x in [0,1,glob,loc,direct,soft]]])
    # Reuse the two previously fitted models. No transition cues or resets.
    state=raw=0
    for block,k in enumerate([0,1,0,1]):
        g,u=simulate(rng,P,Q,12,k)
        a,b=predict(g,bank)
        for i in range(12):
            glob,loc,soft=gates(state) if np.ndim(state) else (0,0,0)
            simple=gates(raw)[1] if np.ndim(raw) else 0
            def score(x):return err(a[i]+x*(b[i]-a[i]),u[i,15])
            timeline.append([seed,block,i,k,glob,np.mean(loc),*[score(x) for x in [0,1,glob,loc,simple,soft,k]]])
            state=update(state,a[i],b[i],g[i,15]);raw=update(raw,a[i],b[i],g[i,15],0)
    return rows,timeline
if __name__=='__main__':
    with Pool(5) as p:res=p.map(run,range(32))
    for j,(path,header) in enumerate([('static','seed case used global_on local_on raw_on one two global local raw soft'),('switch','seed block i k global_on local_on one two global local raw soft informed')]):
        with open(path+'.csv','w') as f:
            w=csv.writer(f);w.writerow(header.split())
            for pair in res:w.writerows(pair[j])
