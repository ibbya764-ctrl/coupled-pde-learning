import pandas as pd,numpy as np,sys
d=pd.concat([pd.read_csv(f) for f in sys.argv[1:]]);O=['random','told','old_formula','mood','0.03','0.06','0.1','0.15','0.2','0.3'];d['arm']=d.arm.astype(str);H=O[4:]
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(315).integers(len(v),size=(5000,len(v)))
    return f'{v.mean():6.2f} [{np.percentile(v[i].mean(1),2.5):.2f}, {np.percentile(v[i].mean(1),97.5):.2f}] above 0 in {(v>0).sum()} of {len(v)}'
for c in('score','noise','hard','mood'):print('\n'+c);print(d.groupby(['room','life','arm'])[c].mean().unstack()[O].round(2).to_string())
u=d.groupby(['room','arm','seed']).score.mean();print('\nMean over the three kinds of life, paired by world, mean [95% interval]')
for r in sorted(d.room.unique()):
    for a in('random','old_formula','told',*H):print(f'room {r}: mood minus {a}'.ljust(36),ci(u[r]['mood']-u[r][a]))
