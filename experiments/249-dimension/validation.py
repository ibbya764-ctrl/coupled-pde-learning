from compete import *
def trial(seed):
    rows=[]
    for layout in ['bands','random']:
        label,(x,y,_,_),(X,Y,Z,W)=world(seed,layout)
        for name in ['field','shrink','refine','ridge']:
            if name=='field':
                A,B=train(x,y,'field',seed)
            if name=='shrink':
                A,B=compete(x,y,seed,.16)
                if layout=='bands' and seed==33:np.savez('hidden.npz',A=A,B=B,label=label)
            if name=='refine':
                S=x.transpose(0,2,1)@x/96;R=x.transpose(0,2,1)@y/96
                active=((A**2).sum(1)+(B**2).sum(2))>1e-6
                for t in range(60):
                    E=R-S@(A@B)
                    da=.16*(E@B.transpose(0,2,1)-.04*A)+.05*lap(A[None])[0]
                    db=.16*(A.transpose(0,2,1)@E-.04*B)+.05*lap(B[None])[0]
                    A=(A+da)*active[:,None,:];B=(B+db)*active[:,:,None]
            if name=='ridge':
                A=np.broadcast_to(np.linalg.solve(S.mean(0)+.15*np.eye(16),R.mean(0)),B.shape)
                B=np.broadcast_to(np.eye(16),A.shape)
            power=(A**2).sum(1)+(B**2).sum(2)
            assert np.isfinite(power).all()
            n=(power>1e-6).sum(1);r=rank(np.linalg.svd(A,compute_uv=False))
            for j in range(6):
                i=label==j
                rows.append([seed,layout,name,names[j],target[j],np.mean(n[i]==target[j]),np.median(n[i]),np.mean(r[i]==target[j]),err(X[i]@A[i]@B[i],W[i]),np.mean((power[i]>1e-4).sum(1)==target[j]),np.mean((power[i]>1e-8).sum(1)==target[j])])
    return rows
if __name__=='__main__':
    with Pool(3) as p:rows=p.map(trial,range(33,49))
    with open('validation.csv','w') as f:
        w=csv.writer(f);w.writerow('seed layout mode family target hit median rank error loose tight'.split())
        for a in rows:w.writerows(a)
