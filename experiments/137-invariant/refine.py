from discover import *
def tune(r,w,e,X,Y,Z):
    # Coupled sites each see local triples and share their scalar readout.
    a,b,c=[features(z,2).reshape(-1,8,8,16) for z in [X,Y,Z]]
    h=features(e[None],2)[0]
    w=np.broadcast_to(w,(8,8,16)).copy()
    for i in range(180):
        x,y,z=a[i%len(a)],b[i%len(a)],c[i%len(a)]
        p,q,t=[(w*m).sum(-1,keepdims=True) for m in [x,y,z]]
        grad=z-p*y-q*x
        w=diffuse(w-.42*(t-p*q)*grad/(.01+(grad**2).sum(-1,keepdims=True)))
        w+=((1-w@h)/(h@h))[...,None]*h
    return w.mean((0,1))
def run(seed):
    r,enc,dec,W,e,x,f,g=setup_world(seed+20000)
    w=field(r,x[np.argsort(f)[::-1][:1024]],2)
    w=w/(features(e[None],2)@w)[0]
    U=units(r.normal(size=(2,512,4)))*np.sqrt(2)
    F=feat(U[0],U[1],'pairs');G=feat(enc(family(r,4096,'rich')),enc(family(r,4096,'rich'))[r.permutation(4096)],'pairs')
    C=G.T@G/len(G)
    repaired=W.reshape(16,4).copy();avail=np.ones(len(F),bool)
    for _ in range(16):
        i=np.argmin(np.where(avail,((F@C)*F).sum(1),np.inf));avail[i]=False
        feat_i=F[i];C+=.1*np.outer(feat_i,feat_i)
        z=enc(dec(U[1,i])@dec(U[0,i]))
        repaired+=.85*np.outer(feat_i,z-feat_i@repaired)/(.001+feat_i@feat_i)
    a,b=[units(r.normal(size=(2048,4)))*np.sqrt(2) for _ in range(2)]
    m=enc(dec(b[:64])@dec(a[:64]))
    models=dict(initial=w,imagined=tune(r,w,e,a,b,compose(W,a,b)),
                repaired=tune(r,w,e,a,b,compose(repaired.reshape(4,4,4),a,b)),
                measured=tune(r,w,e,a[:64],b[:64],m),
                shuffled=tune(r,w,e,a[:64],b[:64],m[::-1]))
    A,B=sample(r,2048),sample(r,2048)
    det=np.linalg.det(A)
    rows=[]
    for name,theta in models.items():
        def score(M):return features(enc(M,0),2)@theta
        p,q,t=score(A),score(B),score(B@A)
        raw=np.eye(4).reshape(4,2,2)
        s=score(raw)
        coeff=np.r_[s,[score((raw[i]+raw[j])[None])[0]-s[i]-s[j] for i in range(4) for j in range(i+1,4)]]
        # Hard tests held out from all weight updates
        S=A.copy();S[:,1]=S[:,0]*.6
        rows.append([seed,name,np.linalg.norm(p-det)/np.linalg.norm(det),np.linalg.norm(p*q-t)/np.linalg.norm(t),np.mean(abs(score(S))),*coeff])
    return rows
if __name__=='__main__':save(run,'refined','seed method error composition singular aa bb cc dd ab ac ad bc bd cd')
