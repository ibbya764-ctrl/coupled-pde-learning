from fast import *
def err(x,y):return 100*np.linalg.norm(x-y)/np.linalg.norm(y)
def move(x,W,start,end):
    return np.einsum('bsi,sik->bsk',np.einsum('bsi,sik->bsk',x,W[start]),W[end].transpose(0,2,1))
def path(x,W,route):
    i=np.arange(64)
    for step in route:
        j=nb[step][i]
        x=move(x,W,i,j);i=j
    return x
def trial(job):
    s,t,k=job
    train,panel,_,_=setup(s,True,t)
    p,x=train(2400)
    w=learn(p,x,k,s,b=.5,gamma=2)
    X,Y,R=panel(64)
    aim=R if t else Y
    one=path(X,w,[1])
    target=Y[:,nb[1]].copy()
    if t:target[:,7::8]=R[:,nb[1][7::8]]
    edge=np.sqrt(((one-target)**2).sum((0,2))/(target**2).sum((0,2)))*100
    out=path(X,w,[1]*8)
    sq=path(X,w,[1,0,3,2])
    coeff=np.sum((out-(Y+R)/2)*(Y-R)/2)/np.sum(((Y-R)/2)**2)
    if s>=1101:np.save(f'W_{s}_{int(t)}_{k}.npy',w)
    return [s,t,k,err(one,target),err(out,aim),err(out,Y),err(out,R),err(path(X,w,[0]*8),Y),err(sq,Y),err(path(X,w,[1]*16),Y),coeff,err(move(X,w,np.arange(N),np.arange(N)),aim),*edge.reshape(8,8).mean(0)]
def batch(name,seeds,ks):
    with Pool(2) as pool,open(name+'.csv','w') as f:
        wr=csv.writer(f);wr.writerow('seed twist k edge loop same flipped vertical square twice coeff broadcast'.split()+list(range(8)))
        for row in pool.imap(trial,[(s,t,k) for s in seeds for t in (False,True) for k in ks]):
            wr.writerow(row);f.flush()
if __name__=='__main__':batch('pilot',[1,2],[4,5,8])
