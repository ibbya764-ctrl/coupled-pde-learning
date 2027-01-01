import pandas as pd,numpy as np
d=pd.read_csv('ring.csv')
print(len(d))
print(d.query('budget==8').groupby(['case','method'])[['closed','pclosed','located','rmse']].mean().round(4))
a=d[d.case.isin(['closed','cut'])].copy()
a['accuracy']=a.closed==(a.case=='closed')
print(a.pivot_table(index='method',columns='budget',values='accuracy').round(4))
b=pd.read_csv('alternatives.csv')
b['ok']=b.case==b.choice
print(b[b.case<4].pivot_table(index='method',columns='budget',values='ok'))
print(b[b.budget==16].groupby(['method','case'])[['ok','confidence','rmse']].mean().round(5))
print(pd.crosstab(b.query('budget==16 and method=="multi"').case,b.query('budget==16 and method=="multi"').choice))
w=pd.read_csv('wave.csv');z=pd.read_csv('continuous.csv')
for s,n in [(d,49152),(b,17280),(w,18432),(z,6144)]:
    print(len(s),n)
    assert len(s)==n and np.isfinite(s.select_dtypes('number')).all().all() and not s.duplicated(['seed','case','rep','method','budget']).any()
for s in [w,z]:
    print(s.pivot_table(index=['case','method'],columns='budget',values='error').round(4))
def ci(x):
    x=100*x
    print('gain pp',x.mean(),np.percentile(np.random.default_rng(38).choice(x,(10000,len(x))).mean(1),[2.5,97.5]))
r=a[a.budget==8].pivot_table(index='seed',columns='method',values='accuracy')
ci((r.adaptive-r.near).values)
for case in ['grid','between','outside']:
    for budget in [4,8,16]:
        x,y=[s[(s.budget==budget)&(s.case==case)].pivot_table(index='seed',columns='method',values='error') for s in [w,z]]
        print(case,budget,'continuous random minus active');ci((y.random-y.adaptive).values)
        print('discrete minus continuous');ci((x.adaptive-y.adaptive).values)
