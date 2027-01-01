import csv,numpy as np
def table(name):
 d=list(csv.DictReader(open(name+'.csv')))
 v={}
 for mode in dict.fromkeys(x['mode'] for x in d):
    rows=[x for x in d if x['mode']==mode]
    assert [int(x['seed']) for x in rows]==list(range(1,17))
    a=np.array([list(x.values())[2:] for x in rows],float)*100
    assert np.isfinite(a).all()
    print(mode,a.mean(0).round(4),'excluding pilot',a[1:].mean(0).round(4),'min max',a[:,0].min(),a[:,0].max())
    v[mode]=a[:,0]
 return v
if __name__=='__main__':
 a=table('out');b=table('diagnostic')
 assert np.allclose(a['field'],b['aligned'])
 for k in ['pooled','explicit','local','fixed','shuffled']:
    delta=a['field']-a[k]
    print('field minus',k,delta.mean(),sum(delta<0),np.percentile(delta[np.random.default_rng(254).integers(16,size=(5000,16))].mean(1),[2.5,97.5]))
 d=list(csv.DictReader(open('realign.csv')))
 for n in ['1','4','16']:
    for k in ['local','field','global','mismatch']:
        scores=np.array([list(t.values())[3:] for t in d if t['mode']==k and t['n']==n],float)*100
        assert scores.shape==(16,3) and np.isfinite(scores).all()
        print(n,k,np.round(scores.mean(0),3))
