from discover import *
def construct(seed):
    r,enc,dec,W,e,x,f,g=setup_world(seed+10000)
    # Hold a quarter aside and compare candidate dimensions by failure/success response.
    out=[]
    for d in [1,2]:
        sel=np.argsort(f[:6144])[::-1][:768]
        w=field(r,x[sel],d)
        v=features(x[6144:],d)@w;order=np.argsort(f[6144:])
        out.append((np.mean(v[order[-256:]]**2)/np.mean(v[order[:256]]**2),d,w))
    rat,d,w=min(out,key=lambda a:a[0])
    w=w/(features(e[None],d)@w)[0]
    def score(z):return features(z,d)@w
    # Construct a direction on the learned zero set by bracketing.
    codes=units(r.normal(size=(1024,4)))*np.sqrt(2)
    v=score(codes);lo=codes[v<0][:128];hi=codes[v>0][:128]
    assert len(lo)==len(hi)==128
    for _ in range(20):
        mid=(lo+hi)/2;neg=score(mid)<0
        lo[neg]=mid[neg];hi[~neg]=mid[~neg]
    hard=units((lo+hi)/2)*np.sqrt(2)
    controls=[('random',codes[:128]),('search',codes[np.argsort(abs(v))[:128]]),('generated',hard)]
    rows=[]
    for name,z in controls:
        m=dec(z);sv=np.linalg.svd(m,compute_uv=False)
        im,ob=report(W,e,dec,z,m)
        rows.append([seed,d,rat,name,(ob>.35).mean(),(im>.35).mean(),(sv[:,1]/sv[:,0]<.05).mean(),np.median(sv[:,1]/sv[:,0])])
    # Candidate scalar relations. External products are supplied only on the evaluation side.
    A,B=sample(r,2048),sample(r,2048)
    u,v=enc(A,0),enc(B,0)
    a,b=score(u),score(v)
    pred=np.stack([a+b,a-b,b-a,a*b,.5*(a+b),a,b])
    internal=score(compose(W,u,v));truth=score(enc(B@A,0))
    losses=np.linalg.norm(pred-internal,axis=1)/np.linalg.norm(internal)
    pick=losses.argmin()
    raw=np.eye(4).reshape(4,2,2)
    single=score(enc(raw,0))
    coeff=np.r_[single,[score(enc((raw[i]+raw[j])[None],0))[0]-single[i]-single[j] for i in range(4) for j in range(i+1,4)]]
    drift=np.linalg.norm(a-np.linalg.det(A))/np.linalg.norm(np.linalg.det(A))
    return rows,[seed,d,pick,losses[pick],np.linalg.norm(pred[pick]-truth)/np.linalg.norm(truth),drift,*coeff]
if __name__=='__main__':
    with Pool(5) as pool:res=pool.map(construct,range(32))
    for path,header,j in [('probes','seed degree ratio method observed internal nearly median_ratio',0),('relations','seed degree pick imagined actual det_error aa bb cc dd ab ac ad bc bd cd',1)]:
        with open(path+'.csv','w') as f:
            w=csv.writer(f);w.writerow(header.split())
            for a in res:w.writerows(a[j] if j==0 else [a[j]])
