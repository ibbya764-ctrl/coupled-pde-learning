from geometry import *
def measure(seed):
    label,_,(X,Y,Z,W)=world(seed)
    d=np.load(f'params{seed}.npz')
    rows=[]
    for k in range(6):
        sites=np.flatnonzero(label==k)
        for i in sites[[0,len(sites)//2,-1]]:
            for name,q in [('raw',X[i]),('hidden',X[i]@d['A'][i]),('metric',X[i]@d['H'][i]),('prediction',X[i]@d['A'][i]@d['B'][i]),('clean',Z[i])]:
                dist=cKDTree(q).query(q[::8],k=[17,33,65,129,257])[0]
                for l in range(3):
                    est=np.log(4)/np.log(dist[:,l+2]/dist[:,l])
                    rows.append([seed,names[k],i,name,16*2**l,np.median(est)])
    return rows
if __name__=='__main__':
    with Pool(3) as p:rows=p.map(measure,range(49,65))
    with open('volume.csv','w') as f:
        w=csv.writer(f);w.writerow('seed family site mode k dimension'.split())
        for r in rows:w.writerows(r)
