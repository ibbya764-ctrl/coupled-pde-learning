import numpy as np,csv
def read(name):return list(csv.DictReader(open(name+'.csv')))
def get(data,key,k=0,n=None):
    if n is None:n=8 if key=='rotations' else (0 if key in ['scratch','unchanged','direct'] else 16)
    r=[a for a in data if a['mode']==key and int(a['training'])==n and int(a['examples'])==k]
    assert [int(a['seed']) for a in r]==list(range(1,17))
    return 100*np.array([list(a.values())[4:] for a in r],float)
def compare(a,b):
    x=a-b
    print(np.round(x.mean(0),3), (x>0).sum(0),np.round(np.percentile(x[np.random.default_rng(244).integers(16,size=(5000,16))].mean(1),[2.5,97.5],axis=0),3))
if __name__=='__main__':
 d=read('transfer')
 for mode in dict.fromkeys(x['mode'] for x in d):
    print(mode,get(d,mode).mean(0).round(2),'state and wave pairs',[[round(float(v),2) for v in get(d,mode,k).mean(0)[[0,3]]] for k in [1,2,4]])
 for n in [1,2,4,8,16]:
    print(n,get(d,'field',0,n).mean(0).round(2),get(d,'local',0,n).mean(0).round(2))
 for mode in ['local','mismatch','pooled']:
    print(mode);compare(get(d,mode),get(d,'field'))
