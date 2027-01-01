import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);u=d.groupby(['way','seed'])[['lesson','ready','false','A']].mean()
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(319).integers(len(v),size=(5000,len(v)))
    return f'{v.mean():6.2f} [{np.percentile(v[i].mean(1),2.5):.2f}, {np.percentile(v[i].mean(1),97.5):.2f}] above 0 in {(v>1e-9).sum()} of {len(v)}'
print(d.groupby(['language','way'],sort=False).mean().drop(columns='seed').round(2).to_string());print('\nBoth languages averaged within a world, then paired by world, mean [95% interval]')
for c in('lesson','A','false'):
    print(c);print('   as_E317 minus after season 1'.ljust(38),ci(u[c]['as_E317']-u[c]['after season 1']))
    for w in d.way.unique()[2:]:print(f'   {w} minus as_E317'.ljust(38),ci(u[c][w]-u[c]['as_E317']))
