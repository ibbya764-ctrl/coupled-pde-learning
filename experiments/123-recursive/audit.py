from topo_check import *
a=pd.read_csv('growth.csv');b=pd.read_csv('metric.csv');c=pd.read_csv('missing.csv')
for frame,n,keys in [(a,1056,['method']),(b,800,['method']),(c,2304,['missing','scale']),(d,2304,['noise','scale'])]:
    assert len(frame)==n and not frame.duplicated(['seed','case']+keys).any()
    assert np.isfinite(frame.select_dtypes('number')).all().all()
c['ok']=[(p,l)==truth[k] for k,p,l in zip(c.case,c.components,c.loops)]
print(c.pivot_table(index=['case','missing'],columns='scale',values='ok').round(3).to_string())
print(a.query('method=="gain"').groupby('case').agg({'value':['mean',lambda x: (x>.1).sum()],'size':'mean'}))
print(a.pivot_table(index='case',columns='method',values='value').round(4))
print(b.pivot_table(index='case',columns='method',values='value').round(4))
print(b[b.method=='choose'].groupby('case')['size'].mean())
for df,l,r in [(a,'stage0','stage3'),(b,'scaled','choose'),(b,'old','choose')]:
    p=df.pivot(index=['case','seed'],columns='method',values='value').dropna(subset=[l,r])
    for case,t in p.groupby(level=0):
        z=(t[l]-t[r]).values*100
        print(case,l,'minus',r,round(z.mean(),2),np.percentile(np.random.default_rng(51).choice(z,(10000,len(z))).mean(1),[2.5,97.5]).round(2))
g=pd.read_csv('gaps.csv')
assert len(g)==2016 and not g.duplicated(['seed','case','missing','scale']).any() and np.isfinite(g.select_dtypes('number')).all().all()
print(g.pivot_table(index=['case','missing'],columns='scale',values='ok').round(3).to_string())
