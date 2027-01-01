import csv,numpy as np
def read(file):return list(csv.DictReader(open(file+'.csv')))
def summarize(s):
    r=np.random.default_rng(2100)
    assert all(int(z['wrong'])==0 for z in s)
    print('discovered word counts',set(z['words'] for z in s))
    for mask in ['scatter','block']:
        for kind in ['flat','curved','rough','all']:
            a={}
            for k in dict.fromkeys(z['method'] for z in s):
                q=[z for z in s if z['mask']==mask and z['method']==k and (kind=='all' or z['kind']==kind)]
                v=np.array([[100*float(z['error']),100*float(z['recovered'])/float(z['hidden']),100*float(z['map_difference'])] for z in q]).reshape(16,-1,3).mean(1)
                assert np.isfinite(v).all()
                a[k]=v
            print(mask,kind,{k:v.mean(0).round(2).tolist() for k,v in a.items()})
            if kind=='all':
                for k,v in a.items():
                    d=a['random'][:,0]-v[:,0]
                    print('random minus',k,round(d.mean(),3),np.percentile(r.choice(d,(5000,16)).mean(1),[2.5,97.5]).round(3))
if __name__=='__main__':
    s=read('bridges');assert len(s)==672;summarize(s)
