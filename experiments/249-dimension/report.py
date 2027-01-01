from dimension import *
def data(file):
 d=list(csv.DictReader(open(file+'.csv')))
 return {m:np.array([list(z.values())[4:] for z in d if z['mode']==m],float).reshape(16,6,-1) for m in dict.fromkeys(z['mode'] for z in d)}
def report(file):
 print(file,'error median correct c90 c99 op')
 d=data(file)
 for m,v in d.items():
    assert np.isfinite(v).all()
    print(m,np.round(v.mean((0,1))*[100,1,100,100,100,100],2))
 print('field by family',d['field'].mean(0).round(3))
 for name in ['local','pooled','average','ridge']:
    delta=(d[name]-d['field']).mean(1)[:,[0,2]]*100
    print(name,'minus field',delta.mean(0).round(3),'lower error wins for field',sum(delta[:,0]>0),'CI',np.percentile(delta[np.random.default_rng(252).integers(16,size=(5000,16))].mean(1),[2.5,97.5],axis=0).round(2))
if __name__=='__main__':
 for file in ['scores','stress']:report(file)
