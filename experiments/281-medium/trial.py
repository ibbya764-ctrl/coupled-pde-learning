from fast import *
side=np.arange(N)%8//4
d=abs(np.indices((8,8)).reshape(2,N,1)-np.indices((8,8)).reshape(2,1,N))
dist=np.minimum(d,8-d).sum(0)
def heat(t):
    a=np.eye(N)
    for _ in range(t):
        a=diffuse(a,.2);np.fill_diagonal(a,1)
    return a
K=heat(1200)
def probe(W,x,y):
    # Each source is injected separately. Heat is linear so batch all responses.
    h=np.einsum('nsi,sik->nsk',x,W)
    out=np.einsum('nsk,dik->nsdi',h,W,optimize=True)*K.T[None,:,:,None]
    loss=((out-y[:,None])**2).sum((0,3))/np.sum(y[:,0]**2)
    return [np.sqrt(loss[dist==i].mean())*100 for i in range(9)]+[100*np.sqrt(loss[(side[:,None]==side)&(dist>=2)].mean()),100*np.sqrt(loss[side[:,None]!=side].mean())]
def trial(s):
    train,test,theta,sign=setup(s,True)
    p,x=train(2400);u,y=test(16)
    assert (dist[np.arange(N),p]==1).all()
    cut=np.where(side[p]==side,p,np.arange(N))
    rows=[]
    for mode,j,l,b,g in [('coupled',p,0,.5,2),('no_flux_learning',p,0,.5,0),('decay',p,.04,.5,0),('isolated',p,0,0,2),('cut',cut,0,.5,2)]:
        w=learn(j,x,8,s,l,b,gamma=g)
        rows.append([s,mode,*probe(w,u,y)])
        if s==1001 or mode=='coupled':np.save(f'{mode}_{s}.npy',w)
    return rows
if __name__=='__main__':
    with Pool(2) as pool,open('results.csv','w') as f:
        writer=csv.writer(f);writer.writerow(['seed','mode',*range(9),'within','across'])
        for rows in pool.imap(trial,range(1001,1009)):writer.writerows(rows);f.flush()
