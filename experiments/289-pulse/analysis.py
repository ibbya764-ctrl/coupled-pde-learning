from pulse import *
from collections import defaultdict
def grouped(source):
    z=defaultdict(list)
    for row in csv.DictReader(open(source+'.csv')):
        key=(row['kind'],row['method'],int(row['correction']),int(row['filtered']),int(row['step']))
        z[key].append([float(row[x]) for x in ('seed','error','signed','invariant')])
    return {k:np.array(a) for k,a in z.items()}
if __name__=='__main__':
    data=grouped('study')
    assert len(data)==3*4*3*2*6
    for key,v in data.items():assert np.array_equal(v[:,0],np.arange(1102,1113)) and np.isfinite(v).all()
    for kind in ['1','0','double']:
        print(kind,'errors 8 16 32 64, signed 8 16, invariant 8')
        for m in ['wave','hop','heat','memory']:
            for n in range(3):
                for f in [0,1]:
                    v=np.array([data[kind,m,n,f,t].mean(0) for t in [8,16,32,64]])
                    print(m,n,f,np.round([*v[:,1],*v[:2,2],v[0,3]],3))
    for t in [8,16,32,64]:
        z=data['1','wave',2,1,t]
        d=data['1','hop',2,1,t][:,1]-z[:,1]
        print(t,'wave error range',z[:,1].min(),z[:,1].max(),'hop minus wave',d.mean(),'wins',sum(d>0))
