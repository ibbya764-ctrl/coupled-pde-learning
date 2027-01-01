from dimension import *
from scipy.spatial import cKDTree
def local_rank(z,n):
    _,idx=cKDTree(z).query(z[::8],k=n)
    p=z[idx];p-=p.mean(axis=1,keepdims=True)
    return rank(np.linalg.svd(p,compute_uv=False))
def intrinsic_run(seed):
    label,(x,y,_,_),(X,Y,Z,W)=world(seed)
    A,B=train(x,y,'field',seed)
    # The first 96 examples do not change. Increase independent test coverage.
    # Reuse the same simulator but reproduce draws with test length 1024.
    from expanded import world as dense
    _,(x2,_,_,_),(X,_,Z,_)=dense(seed)
    assert np.array_equal(x,x2)
    rows=[]
    for j in range(6):
        sites=np.flatnonzero(label==j)
        for idx in sites[[0,len(sites)//2,-1]]:
            for method,z in [('hidden',X[idx]@A[idx]),('clean_hidden',Z[idx]@A[idx]),('raw',X[idx]),('clean_raw',Z[idx])]:
                for k in [16,48]:
                    rr=local_rank(z,k)
                    rows.append([seed,names[j],idx,method,k,np.median(rr),np.mean(rr==intrinsic[j])])
    return rows
if __name__=='__main__':
    with Pool(3) as pool:rows=pool.map(intrinsic_run,range(1,17))
    with open('intrinsic.csv','w') as f:
        w=csv.writer(f);w.writerow('seed family site mode k median hit'.split())
        for a in rows:w.writerows(a)
