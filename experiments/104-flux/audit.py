import pandas as pd,numpy as np
for name,fields,m,count in [('flow',['case'],'memory',1792),('transfer',['case','change'],'edges',1152)]:
    s=pd.read_csv(name+'.csv')
    assert len(s)==count and np.isfinite(s[['mae','error']]).all().all()
    table=s.pivot(index=fields+['seed'],columns='method',values='error')*100
    assert table.notna().all().all()
    print(table.groupby(level=fields).mean().round(2).to_string())
    for key,v in table.groupby(level=fields):
        assert len(v)==32
        diff=(v.adaptive-v[m]).values
        print(key,'adaptive minus edge memory pp',round(diff.mean(),2),np.percentile(np.random.default_rng(123).choice(diff,(10000,32)).mean(1),[2.5,97.5]).round(2),'wins',(diff>0).sum())
df=pd.read_csv('paths.csv')
assert len(df)==1920 and np.isfinite(df[['error','mae']]).all().all()
p=df.pivot(index=['case','change','seed'],columns='method',values='error')*100
assert p.notna().all().all()
print(p.groupby(level=[0,1]).mean().round(2).to_string())
for change,g in p.groupby(level=1):
    v=g.groupby(level=2).mean()
    print(change,v.mean().round(2).to_dict())
    for other in ['fixed','current','raw','paths']:
        d=(v[other]-v.guard).values
        print(other,'minus guard pp',round(d.mean(),2),np.percentile(np.random.default_rng(5).choice(d,(10000,32)).mean(1),[2.5,97.5]).round(2))
