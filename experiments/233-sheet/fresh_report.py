import csv,numpy as np
rows=list(csv.DictReader(open('fresh/heldout.csv')))
models=['none','random20','independent','ring','smooth','archive']
names=['Current estimate only','20 random snapshots','Independent writes','Spatial + ring diffusion','Spatial diffusion','Growing archive']
def data(k):
 r=[x for x in rows if x['model']==k]
 assert [int(x['seed']) for x in r]==list(range(1,17))
 return 100*np.array([list(x.values())[3:] for x in r],float)
v={k:data(k) for k in models}
if __name__=='__main__':
 print('Number of returns',sum(int(x['returns']) for x in rows if x['model']=='smooth'))
 print('columns: recall novel long overall wave')
 for k in models:print(k,np.round(v[k].mean(0),4))
 for k in models:
    if k=='smooth':continue
    delta=v[k]-v['smooth']
    ci=np.percentile(delta[np.random.default_rng(238).integers(16,size=(10000,16))].mean(1),[2.5,97.5],axis=0)
    print(k,'minus smooth, means/interval, smooth wins')
    print(np.round(np.vstack([delta.mean(0),ci]),4), (delta>0).sum(0))
