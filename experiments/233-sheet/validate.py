from predict import *
def run(seed):
    z=np.load(f'mixed{seed}.npz')['z']
    M=relation(z[:-1],z[1:])
    F=np.zeros_like(M[0]);out=[];records=[]
    for t in range(len(M)-1):
        x,y=z[t:t+2]
        e=((action(F,x)-y)**2).sum(-1)/.14**2 if t else np.ones(len(x))
        e=smooth(e[None])[0];w=e**2/(e**2+.2**2)
        F+=relation(x[None],(y-action(F,x))[None],n=18)[0]
        out.append((1-w[:,None])*action(F,y)+w[:,None]*action(M[t],y))
        records.append(F.copy())
    return z,np.asarray(records),np.asarray(out)
from factor import run_field
from fresh_world import generate,dt,predict_rate,err,save
def trial(seed):
    z,F,now=run(seed)
    predictions={}
    for name,align,spread in [('smooth','smooth',0),('independent',False,0),('ring','smooth',.12)]:
        p,W,mass=run_field(z,F,now,16,spread,False,seed,False,align,False)
        predictions[name]=p
        if name=='smooth' and seed==1:
            short=run_field(z[:80],F[:78],now[:78],16,0,False,seed,False,align,False)[0]
            assert np.allclose(short,p[:79])
    rng=np.random.default_rng(239000+seed)
    idx=[]
    predictions['none']=np.concatenate([np.zeros_like(z[:1]),now])
    for key in ['archive','random20']:predictions[key]=np.zeros_like(z[:-1])
    for t in range(len(z)-2):
        x,y=z[t:t+2]
        for key,i in [('archive',slice(t)),('random20',idx)]:
            if not t:predictions[key][1]=now[0];continue
            B=F[i]
            E=((action(B,x)-y)**2).sum(-1)/.14**2
            for _ in range(4):E=smooth(E)
            s=np.exp(-E/.052)
            predictions[key][t+1]=(now[t]+(s[...,None]*action(B,y)).sum(0))/(1+s.sum(0)[:,None])
        if t<20:idx.append(t)
        else:
            a=rng.integers(t+1)
            if a<20:idx[a]=t
    d=np.load(f'mixed{seed}.npz');m=np.load(f'model{seed}.npz')
    S,a,b,U,V=generate(seed,True);assert np.array_equal(S,d['S'])
    keep=(d['visit'][:,d['region']]>1)&(d['age'][:,d['region']]==1)
    ix=np.where(keep.any(1))[0]
    mask=keep[ix].reshape(-1,16)
    def select(a):return a.reshape(len(S),16,16,16)[ix].reshape(-1,16,16)
    def advance(u,v,z):
        W=m['w']+((z[ix]+d['origin']).reshape(-1,16,2)[:,:,None,:]@m['B'])
        h=u+dt*.5*predict_rate(u,v,W);k=v+dt*.5*predict_rate(v,u,W)
        return u+dt*predict_rate(h,k,W),v+dt*predict_rate(k,h,W)
    u,v=advance(select(a),select(b),d['z'])
    target=np.stack([q[ix+1].reshape(-1,16,16) for q in (U,V)])
    age=d['age'][:,d['region']];ids=d['ids'][:,d['region']]
    novel=(age==1)&(ids>=6)
    long=keep&(d['gap'][:,d['region']]>=6)
    rows=[]
    for name,p in predictions.items():
        assert np.isfinite(p).all()
        val=np.stack(advance(*advance(u,v,p),p))
        wave=err(val[:,mask],target[:,mask])
        def score(g):return err(p[g],z[1:][g])
        rows.append([seed,name,keep.sum()//128,score(keep),score(novel),score(long),score(slice(1,None)),wave])
    return rows
if __name__=='__main__': save(trial,'heldout','seed model returns recall novel long overall wave')
