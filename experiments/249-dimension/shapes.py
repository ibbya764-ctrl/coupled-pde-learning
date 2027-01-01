from compete import *
def test(seed):
    label,(x,y,_,_),(X,Y,Z,W)=world(seed)
    A,B=compete(x,y,seed,.16)
    if seed==33:assert np.allclose(A,np.load('hidden.npz')['A'])
    rows=[]
    for name,M in [('raw',X),('hidden',X@A),('clean',Z)]:
        # Orthogonal projection to top two for display-free occupancy diagnostic
        U,s,V=np.linalg.svd(M,full_matrices=False)
        p=U[:,:,:2]*s[:,None,:2]
        r2=(p*p).sum(2)
        centre=(r2<.25*r2.mean(1,keepdims=True)).mean(1)
        for k in [1,2]:
            rows.append([seed,name,names[k],centre[label==k].mean()])
    return rows
if __name__=='__main__':
    with Pool(3) as p:rows=p.map(test,range(33,49))
    with open('shapes.csv','w') as f:
        w=csv.writer(f);w.writerow('seed mode family central_fraction'.split())
        for a in rows:w.writerows(a)
    R=np.array([[q[-1] for q in a] for a in rows])
    print('raw hidden clean, each circle/disc',R.mean(0),'separated',sum(R[:,2]<R[:,3]))
