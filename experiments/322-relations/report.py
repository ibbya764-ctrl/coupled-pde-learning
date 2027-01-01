import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);e=d[d.domain>=8];A=list(d.arm.unique());pd.set_option('display.width',200)
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(322).integers(len(v),size=(5000,len(v)));return f'{v.mean():6.2f} [{np.percentile(v[i].mean(1),2.5):.2f}, {np.percentile(v[i].mean(1),97.5):.2f}] above 0 in {(v>0).sum()} of {len(v)}'
print('Forecast error in domains 9 to 16. Rows are worlds, by what their domains share.')
for c,n in(('first','First meeting with a domain'),('all','All four meetings')):print('\n'+n);print(e.groupby(['kind','arm'],sort=False)[c].mean().unstack()[A].round(2).to_string())
print('\nEarned trust in each kind of lesson');print(e[e.arm=='earned'].groupby('kind',sort=False)[[c for c in e if c.startswith('trust_')]].mean().round(1).to_string())
u=e.groupby(['kind','arm','seed'])['first'].mean();print('\nFirst meeting, paired by world, mean [95% interval]. Above 0 means earned is better.')
for k in d.kind.unique():
    for a in A:
        if a!='earned' and (k,a) in u.index.droplevel(2):print(f'   {k}: {a} minus earned'.ljust(40),ci(u[k][a]-u[k]['earned']))
w=u.unstack('arm')[A].groupby('kind').mean().drop(['nothing','bent']);print('\nWorst kind of world for each arm (first meeting, error above told)');print((w.sub(w['told'],axis=0)).max().round(2).to_string())
