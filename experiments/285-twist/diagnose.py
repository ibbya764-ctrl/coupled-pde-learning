import numpy as np,csv
def check(w):
    v=np.linalg.svd(w,full_matrices=False)[2][:,:4,:].reshape(8,8,4,-1)
    out=[]
    for axis in (1,0):
        overlaps=v@np.roll(v,-1,axis=axis).swapaxes(-1,-2)
        sign=np.linalg.slogdet(overlaps)[0].prod(axis=axis)
        angle=np.degrees(np.arccos(np.clip(np.linalg.svd(overlaps,compute_uv=False)[...,-1],0,1)))
        out.extend([(sign<0).sum(),angle.mean(),angle.std(),angle.max(),angle.sum(axis=axis).mean()])
    return out
if __name__=='__main__':
    rows=list(csv.DictReader(open('results.csv')))
    with open('geometry.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['seed','twist','k']+[d+j for d in ['h','v'] for j in ['flips','mean','sd','max','sum']])
        for t in (0,1):
            for k in (4,5,8):
                r=[a for a in rows if a['twist']==str(bool(t)) and int(a['k'])==k]
                assert len(r)==12
                data=np.array([[float(x[m]) for m in 'edge loop vertical square twice coeff broadcast'.split()] for x in r])
                z=[]
                for x in r:
                    a=check(np.load(f"W_{x['seed']}_{t}_{k}.npy"))
                    wr.writerow([x['seed'],t,k,*a]);z.append(a)
                print(t,k,'means',data.mean(0).round(3),'coeff range',data[:,5].min().round(3),data[:,5].max().round(3))
                print('geometry',np.mean(z,0).round(3))
