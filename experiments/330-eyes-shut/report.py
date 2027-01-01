"""python report.py results16.csv.gz ..."""
import sys,pandas as pd,numpy as np
ORDER=['turn, flatten','flatten, turn']
def boot(n):return np.random.default_rng(330).integers(n,size=(5000,n))
def ci(v):v=np.asarray(v,float);b=v[boot(len(v))].mean(1);return f'{v.mean():6.3f} [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}] above 0 in {(v>0).sum()} of {len(v)}'
def closed(no,a,best):i=boot(len(no));f=lambda x,y,z:(x-y)/(x-z);b=f(no[i].mean(1),a[i].mean(1),best[i].mean(1));return f'{100*f(no.mean(),a.mean(),best.mean()):4.0f}% [{np.percentile(b,2.5)*100:.0f}, {np.percentile(b,97.5)*100:.0f}]'
def main(file):
    d=pd.read_csv(file);d['what']=np.where(d.pair.isin(ORDER),'order matters','order is nothing');d['plan']=d.shown.astype(str)+' shown, '+d.go.astype(str)+' run';plans=list(d['plan'].unique());arms=list(d.arm.unique())
    V=lambda a,r,w=None,p=plans[:3],c='wrong':d[(d.arm==a)&(d.run==r)&d['plan'].isin(p)&((d.what==w) if w else True)].groupby('seed')[c].mean().sort_index().to_numpy()
    print(f'\n===== {d.touches.iloc[0]} touches, {d.seed.nunique()} worlds. How wrong the picture is at the end. 1 is an empty picture =====')
    for w in('order matters','order is nothing'):print('\n'+w);print(d[d.what==w].groupby(['run','arm','plan'],sort=False).wrong.mean().unstack([1,2]).round(2).to_string())
    print('\nPaired by world. Each change imagined for 5 moments, mean over shown 4, 8 and 20\n\n1. Where order matters: each way minus the sheet\'s own (twice)')
    for r in d.run.unique():
        if r!='twice':print('  ',r.ljust(18),ci(V('sheet',r,'order matters')-V('sheet','twice','order matters')))
    print('\n2. Other arms minus sheet, each in its own way (twice), all pairs')
    for a in arms:
        if a!='sheet':print('  ',a.ljust(9),ci(V(a,'twice')-V('sheet','twice')),'  share of the distance from no past to told that the sheet closes' if a=='quick' else '',closed(V('quick','twice'),V('sheet','twice'),V('sheet','told')) if a=='quick' else '')
        for p in plans if a!='sheet' else []:print('      ',p.ljust(18),ci(V(a,'twice',None,[p])-V('sheet','twice',None,[p])),closed(V('quick','twice',None,[p]),V('sheet','twice',None,[p]),V('sheet','told',None,[p])) if a=='quick' else '')
    print('\n3. Is it lost, and does it know? Share of pictures worse than an empty one')
    for r in('copies','once','twice'):print('  ',r.ljust(8),{p:round(float((d[(d.arm=='sheet')&(d.run==r)&(d['plan']==p)].wrong>1).mean()),2) for p in plans})
    print('   long dreams (15 each), once minus twice',ci(V('sheet','once',None,plans[3:])-V('sheet','twice',None,plans[3:])))
    print('   disagreement against how wrong, rank correlation');q=d[d.run=='twice']
    for a in arms:print('     ',a.ljust(9),'all lengths',round(q[(q.arm==a)&(q.go==5)].disagree.corr(q[(q.arm==a)&(q.go==5)].wrong,method='spearman'),2),{p:round(q[(q.arm==a)&(q['plan']==p)].disagree.corr(q[(q.arm==a)&(q['plan']==p)].wrong,method='spearman'),2) for p in plans})
    print('\nloudest place in any picture',d[d.run!='told'].groupby('arm').loud.max().round(2).to_dict())
if __name__=='__main__':[main(x) for x in sys.argv[1:]]
