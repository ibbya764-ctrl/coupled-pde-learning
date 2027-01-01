import pandas as pd, numpy as np
d=pd.read_csv('challenge.csv')
assert len(d)==6144 and not d.duplicated(['seed','rep','case','method','budget']).any() and np.isfinite(d.select_dtypes('number')).all().all()
print(d.groupby(['budget','case','method'])[['flag','pnew','old','expanded','gated']].mean().round(6).to_string())
print(d.query('case<4').groupby(['budget','method']).flag.mean())
for budget in [16,24]:
 for case in [4,5]:
    s=d.query('budget==@budget and case==@case').pivot_table(index='seed',columns='method',values='gated')
    z=(s['return']-s.cross).values
    print(budget,case,'RMSE reduction',z.mean(),np.percentile(np.random.default_rng(11).choice(z,(10000,len(z))).mean(1),[2.5,97.5]))
