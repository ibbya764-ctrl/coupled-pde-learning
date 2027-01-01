from relations import *
from scipy.sparse import csr_matrix
def heat(y,anchors,k):
    d=pair(y,y);near=np.argsort(d,axis=1)[:,1:k+1]
    W=np.zeros_like(d);W[np.arange(len(y))[:,None],near]=1
    W=(W+W.T)/2
    P=csr_matrix(.5*np.eye(len(y))+.5*W/W.sum(1,keepdims=True))
    h=np.eye(len(y))[:,anchors];out=[]
    for t in range(32):
        h=P@h
        if t in [3,11,31]:out.append(h/(h.mean(0)+1e-10))
    return np.log(1e-5+np.column_stack(out))
def trial(seed):
    rng=np.random.default_rng(4780000+seed);rows=[]
    z=rng.permutation(256);phase=np.stack([z%16,z//16],1)*np.pi/8
    base=np.c_[np.cos(phase),np.sin(phase)]
    # Source transition table. It is not shown in the other code.
    move=np.argsort(z)[(z%16+3)%16+16*((z//16+5)%16)]
    for case in ['clean','warped','strong','noise','unrelated']:
        a,b=[np.linalg.qr(rng.normal(size=(12,12)))[0][:4] for _ in range(2)]
        x=base@a;y=base@b
        if case in ['warped','strong']:y+= (.6 if case=='warped' else 1.)*y**2
        if case=='unrelated':y=y[rng.permutation(len(y))]
        s=.06 if case=='noise' else .005
        x+=rng.normal(0,s,x.shape);y+=rng.normal(0,s,y.shape)
        order=rng.permutation(256);y=y[order];inv=np.argsort(order)
        anchors=rng.choice(256,8,replace=False);mask=np.ones(256,bool);mask[anchors]=False
        test=np.where(mask&mask[move])[0]
        choices=[]
        for k in [0,2,4,6,8,12]:
            if k:
                A=heat(x,anchors,k);B=heat(y,inv[anchors],k)
            else:A=pair(x,x[anchors]);B=pair(y,y[inv[anchors]])
            # For each landmark hide its source column(s), rank true match among all sites.
            score=0
            for j,i in enumerate(anchors):
                keep=np.arange(A.shape[1])%len(anchors)!=j
                dist=pair(A[i:i+1,keep],B[:,keep])[0]
                score+=np.log1p((dist<dist[inv[i]]-1e-9).sum())
            D=pair(A,B)
            # target to source, apply source lookup, then source back to target
            src=D[:,inv[test]].argmin(0)
            pred=order[D[move[src]].argmin(1)]
            choices.append((score,k,(pred==move[test]).mean()))
        best=min(choices);rows.append([seed,case,best[1],best[2],choices[0][2],choices[2][2]])
    return rows
if __name__=='__main__':
    with Pool(5) as p:res=p.map(trial,range(32))
    with open('select_map.csv','w') as f:
        w=csv.writer(f);w.writerow('seed case choice selected straight four'.split())
        for a in res:w.writerows(a)
