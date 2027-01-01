import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);pd.set_option('display.width',220);d['stage']=pd.cut(d.n,[0,10,20,40,60,70,80,100,120],labels=['1-10','11-20','21-40','41-60','61-70','71-80','81-100','101-120'])
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(325).integers(len(v),size=(5000,len(v)));return f'{v.mean():6.3f} [{np.percentile(v[i].mean(1),2.5):.3f}, {np.percentile(v[i].mean(1),97.5):.3f}] above 0 in {(v>0).sum()} of {len(v)}'
print('Error on each new problem after 32 touches. The world changes after problem 60. The number after each name is quiet waves (or stirrings) per problem.')
for fa in sorted(d.fade.unique()):print(f'\nLinks fade {fa:.1%} a step');print(d[d.fade==fa].groupby(['arm','stage'],observed=True,sort=False).e.mean().unstack().round(3).to_string())
x=d[d.n.between(41,60)|d.n.between(101,120)].assign(life=lambda x:np.where(x.n>60,'second','first'));print('\nStrength of true links, and share of walls breached');print(x.groupby(['fade','arm','life'],sort=False)[['good','breach']].mean().unstack().round(2).to_string())
V=lambda a,lo,hi,fa:d[(d.arm==a)&(d.fade==fa)&d.n.between(lo,hi)].groupby('seed').e.mean().sort_index().to_numpy()
print('\nPaired by world, mean [95% interval]')
for fa in(.005,.02):
    for n,a,b,lo,hi in(('settled','none','waves_own 1',41,60),('settled','louder','waves_own 1',41,60),('settled','by_itself 1','waves_own 1',41,60),('settled','stir 1','waves_own 1',41,60),('settled','waves_own 4','waves_own 1',41,60),('after the change','waves_own 1','none',61,80),('after the change','waves_own 4','none',61,80),('after the change','stir 4','none',61,80),('after the change','waves_own 1','listens 1',61,80),('after the change','waves_own 2','listens 2',61,80),('settled','waves_own 2','listens 2',41,60),('whole life','none','waves_own 1',1,120),('whole life','waves_own 1','listens 1',1,120),('whole life','waves_own 1','listens 2',1,120)):print(f'fade {fa:.1%}, {n}: {a} minus {b}'.ljust(62),ci(V(a,lo,hi,fa)-V(b,lo,hi,fa)))
