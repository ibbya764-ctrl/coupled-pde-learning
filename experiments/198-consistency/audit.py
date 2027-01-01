import numpy as np,csv
def read(name):
    return list(csv.DictReader(open(name+'.csv')))
def summary(s):
    rng=np.random.default_rng(117)
    for case in dict.fromkeys(z['case'] for z in s):
        for kind in ['flat','curved']:
            a=[z for z in s if z['case']==case and z['kind']==kind]
            for key in dict.fromkeys(z['method'] for z in a):
                v=np.array([[float(z[k]) for k in ['error','gap','repeat']] for z in a if z['method']==key]).reshape(16,-1,3).mean(1)
                assert np.isfinite(v).all()
                if key=='raw':base=v[:,0]
                delta=100*(base-v[:,0])
                print(case,kind,key,'wave% gap repeat',np.round(v.mean(0)*[100,1,1],5),'gain 95%',np.round(np.percentile(rng.choice(delta,(5000,16)).mean(1),[2.5,97.5]),3),'range',np.round([v[:,2].min(),v[:,2].max()],3))
if __name__=='__main__':
    s=read('outcomes');assert len(s)==672
    summary(s)
