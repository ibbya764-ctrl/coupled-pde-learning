import numpy as np, csv
from itertools import combinations
def persistence(x):
    # Vietoris-Rips H1 over F2. Each triangle arrives with its longest edge.
    D=np.linalg.norm(x[:,None]-x[None,:],axis=-1)
    D/=D.max()
    edges=sorted(combinations(range(len(x)),2),key=lambda e:D[e])
    incident=[{} for _ in x];pivots={};bars=[]
    for i,(u,v) in enumerate(edges):
        for w in incident[u].keys() & incident[v].keys():
            col=(1<<i)|(1<<incident[u][w])|(1<<incident[v][w])
            while col:
                j=col.bit_length()-1
                if j not in pivots:
                    pivots[j]=col
                    bars.append(D[u,v]-D[edges[j]])
                    break
                col^=pivots[j]
        incident[u][v]=incident[v][u]=i
    assert len(pivots)==len(edges)-len(x)+1
    return sorted(bars,reverse=True)[:3]
def decode(a,z,tr,te):
    def feature(x): return np.c_[x,np.ones(len(x))]
    target=np.c_[np.cos(tr),np.sin(tr)]
    y=feature(z)@np.linalg.lstsq(feature(a),target,rcond=None)[0]
    delta=np.angle(np.exp(1j*(np.arctan2(y[:,2:],y[:,:2])-te)))
    return np.mean(abs(np.degrees(delta)),axis=0)
if __name__=='__main__':
    assert np.allclose(persistence(np.arange(6)[:,None]),0)
    assert np.isclose(persistence(np.array([[0,0],[1,0],[0,1],[1,1]]))[0],1-1/np.sqrt(2))
    data=list(csv.DictReader(open('results.csv')))
    assert len(data)==864
    with open('metrics.csv','w') as f:
        wr=csv.writer(f);wr.writerow('task seed train1 train2 train3 test1 test2 test3 angle1 angle2 err1 err2 err4'.split())
        for task in ('arc','loop','pair','isolated'):
            arr=[]
            for seed in range(801,813):
                d=np.load(f'codes_{seed}_{task}_4.npz')
                a,z,tr,te=[d[k] for k in ('a','z','tr','te')]
                assert not np.isclose(tr[:,None],te[None]).any()
                e=[100*float(r['err']) for r in data if r['task']==task and int(r['seed'])==seed and r['step']=='80']
                assert len(e)==3
                row=[*persistence(a),*persistence(z),*decode(a,z,tr,te),*e]
                arr.append(row);wr.writerow([task,seed,*row])
            print(task)
            for fn in [np.mean,np.min,np.max]:print(fn(arr,axis=0).round(3))
