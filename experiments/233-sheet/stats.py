import numpy as np,csv
def load(f):return list(csv.DictReader(open(f+'.csv')))
def val(data,name,cat,age):
 return {int(x['seed']):100*float(x['error']) for x in data if x['method']==name and x['category']==cat and int(x['age'])==age}
def diff(data,a,b,c,k):
 x=val(data,a,c,k);y=val(data,b,c,k)
 d=np.array([x[i]-y[i] for i in x])
 print(a,'minus',b,c,k,len(d),d.mean().round(3),sum(d>0),np.round(np.percentile(d[np.random.default_rng(232).integers(len(d),size=(5000,len(d)))].mean(1),[2.5,97.5]),3))
if __name__=='__main__':
 d=load('memory')
 print('all, initial1, novel1, repeat0/1/2/3/4/5, second1, long1')
 for n in dict.fromkeys(r['method'] for r in d):
    print(n,np.round([np.mean(list(val(d,n,c,k).values())) for c,k in [('all',-1),('initial',1),('novel',1)]+[('repeat',k) for k in range(6)]+[('second',1),('long',1)]],2))
 for c in ['novel','repeat','second','long']:
    for m in ['blend','short','compressed','fresh']:diff(d,m,'full',c,1)
