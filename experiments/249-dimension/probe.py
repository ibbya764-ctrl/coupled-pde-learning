from dimension import *
def experiment(seed):
    rows=[]
    for labelset in ['bands','random']:
        label,(x,y,_,_),(X,_,Z,W)=world(seed,labelset)
        A,B=train(x,y,'field',seed)
        # A common whitened probe. An orthogonal input preserves singular values.
        op=A@B
        common=rank(np.linalg.svd(A,compute_uv=False))
        natural=rank(np.linalg.svd(X@A,compute_uv=False))
        out=rank(np.linalg.svd(op,compute_uv=False))
        target_rank=np.asarray(target)[label]
        # Actual weights after fitting. No evaluation cutoff used to fit the fields.
        for j,tag in enumerate(names):
            i=label==j
            rows.append([seed,labelset,tag,target[j],np.mean(common[i]==target[j]),np.median(common[i]),np.mean(out[i]==target[j]),np.mean(natural[i]==target[j]),np.mean(np.linalg.norm(A[i],axis=1).min(axis=1))])
    return rows
if __name__=='__main__':
    with Pool(3) as p:rows=p.map(experiment,range(1,17))
    with open('probes.csv','w') as f:
        w=csv.writer(f);w.writerow('seed layout family target common_hit common_median output_hit natural_hit min_norm'.split())
        for r in rows:w.writerows(r)
