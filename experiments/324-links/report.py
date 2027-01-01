import pandas as pd,numpy as np,sys
n=sys.argv[1];l=pd.read_csv(n+'_learn.csv');q=pd.read_csv(n+'_quiet.csv');pd.set_option('display.width',220)
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(324).integers(len(v),size=(5000,len(v)));return f'{v.mean():6.3f} [{np.percentile(v[i].mean(1),2.5):.3f}, {np.percentile(v[i].mean(1),97.5):.3f}] above 0 in {(v>0).sum()} of {len(v)}'
l['stage']=pd.cut(l.n,[0,1,5,10,20,40,60],labels=['1','2-5','6-10','11-20','21-40','41-60']);print('LEARNING. Error on a new problem after 32 touches on 256 places. About 1 = knows nothing')
for a in('walls','flipped'):print('\n'+a);print(l[l.life==a].groupby(['arm','stage'],observed=True,sort=False).e32.mean().unstack().round(2).to_string())
print('\nQUIET SEASON. Same score after so many quiet steps, by how many problems the lesson came from')
for c,t in(('e32','error'),('lost','share of true links lost'),('leak','share of walls breached')):print('\n'+t);print(q.groupby(['kind','lesson','steps'],sort=False)[c].mean().unstack(['lesson','steps']).round(2).to_string())
L=lambda a,lf,c='e32':l[(l.arm==a)&(l.life==lf)&(l.n>40)].groupby('seed')[c].mean().sort_index().to_numpy();Q=lambda k,n,s,c='e32':q[(q.kind==k)&(q.lesson==n)&(q.steps==s)].groupby('seed')[c].mean().sort_index().to_numpy()
print('\nPaired by world, mean [95% interval]')
for lf in('walls','flipped'):
    for a in('alone','even','unsigned','rearranged','anywhere','told'):print(f'problems 41-60, {lf}: {a} minus links'.ljust(56),ci(L(a,lf)-L('links',lf)))
for n in(60,20,8):
    for k in('none','stir','waves','by_itself','louder'):print(f'lesson {n}, 200 quiet steps: {k} minus waves_own'.ljust(56),ci(Q(k,n,200)-Q('waves_own',n,200)))
    for s in(50,200,600):print(f'lesson {n}, {s} steps: before quiet minus after, waves_own'.ljust(56),ci(Q('kept',n,0)-Q('waves_own',n,s)))
