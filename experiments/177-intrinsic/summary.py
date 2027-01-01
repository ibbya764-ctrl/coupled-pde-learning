import numpy as np,csv
def read(f):return list(csv.DictReader(open(f+'.csv')))
r=read('reaction')+read('baseline')+read('feedback')
for cond in ['covered','missing']:
 for h in ['1','4','8']:
    d={k:np.array([float(a['error'])*100 for a in r if a['coverage']==cond and a['steps']==h and a['method']==k]) for k in ['local','reaction','isolated','shuffled','feedback','weak']}
    assert all(len(a)==16 and np.isfinite(a).all() for a in d.values())
    print(cond,h,{k:float(round(v.mean(),3)) for k,v in d.items()})
c=read('connection')
for kind in ['flat','curved']:
 for name in ['field','shuffle','zero_twist']:
    a=np.array([[float(v) for v in list(z.values())[3:]] for z in c if z['kind']==kind and z['method']==name])
    print(kind,name,a.mean(0),a[:,-1].max())
