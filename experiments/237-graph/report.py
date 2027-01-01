import csv,numpy as np
def summary(file):
    rows=list(csv.DictReader(open(file+'.csv')))
    models=list(dict.fromkeys(x['name'] for x in rows))
    def get(model):
        r=[x for x in rows if x['name']==model]
        assert [int(x['seed']) for x in r]==list(range(1,17))
        return np.array([list(x.values())[3 if file=='evaluation' else 2:] for x in r],float)*100
    if file=='evaluation':print('returns',sum(int(x['returns']) for x in rows if x['name']=='base'))
    for m in models:
        a=get(m);assert np.isfinite(a).all()
        print(m,np.round(a.mean(0),5))
    def compare(a,b):
        x=get(a)-get(b)
        ci=np.percentile(x[np.random.default_rng(241).integers(16,size=(10000,16))].mean(1),[2.5,97.5],axis=0)
        print(a,'minus',b,np.round(x[:,0].mean(),5),np.round(ci[:,0],5),sum(x[:,0]>0))
    for m in models[1:]:compare('base',m)
    if file=='evaluation':
        compare('permuted','history');compare('permuted_write','history_write')
if __name__=='__main__':
    summary('evaluation');summary('physical_test')
