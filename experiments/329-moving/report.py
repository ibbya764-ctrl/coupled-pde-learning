"""python report.py results16.csv.gz results8.csv.gz watch.csv"""
import sys,pandas as pd,numpy as np
WINS=['m1_4','m5_8','m9_15','m16_30','m31_45'];TESTS=['usual','three','back','fast','new']
def boot(n):return np.random.default_rng(329).integers(n,size=(5000,n))
def ci(v):v=np.asarray(v,float);b=v[boot(len(v))].mean(1);return f'{v.mean():6.3f} [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}] above 0 in {(v>0).sum()} of {len(v)}'
def closed(no,a,best):
    """share of the distance between knowing nothing beforehand and knowing the law that is closed"""
    i=boot(len(no));f=lambda x,y,z:(x-y)/(x-z);b=f(no[i].mean(1),a[i].mean(1),best[i].mean(1));return f'{100*f(no.mean(),a.mean(),best.mean()):4.0f}% [{np.percentile(b,2.5)*100:.0f}, {np.percentile(b,97.5)*100:.0f}]'
def main(files,watch=None):
    for file in files:
        d=pd.read_csv(file);A=list(d.arm.unique());V=lambda a,t,c='early':d[(d.arm==a)&(d.test==t)].groupby('seed')[c].mean().sort_index().to_numpy()
        print(f'\n===== {d.touches.iloc[0]} of 256 places touched each moment, {d.seed.nunique()} worlds =====');print('\nError (1 is knowing nothing) by moments since the switch')
        for t in TESTS:print('\n'+t);print(pd.DataFrame({a:[V(a,t,c).mean() for c in WINS] for a in A},index=[w[1:].replace('_',' to ') for w in WINS]).T.round(3).to_string())
        print('\nPaired by world, moments 5 to 15, mean [95% interval]')
        print('\n1. Share of the distance from no past (quick) to being told that is closed')
        for a in A:
            if a not in('told','quick'):print('  ',a.ljust(9),' | '.join(t+closed(V('quick',t),V(a,t),V('told',t)) for t in TESTS))
        for a in A:
            if a=='sheet':continue
            print(f'\n{a} minus sheet')
            for t in TESTS:print('  ',t.ljust(7),ci(V(a,t)-V('sheet',t)))
        print('\n2. With age: a new stretch early in life (stretches 2 to 16) minus late (32 to 45), moments 5 to 15')
        for a in A:print('  ',a.ljust(9),ci(V(a,'life0')-V(a,'life30')))
        print('\n3. When the new kind is there to stay: sheet minus quick, by moments since the switch')
        for c in WINS:print('  ',c[1:].replace('_',' to ').ljust(9),ci(V('sheet','new',c)-V('quick','new',c)))
        print('\nloudest place in any test',d.groupby('arm').loud.max().round(2).to_dict())
    if watch:
        w=pd.read_csv(watch);print('\n===== Just watching =====');g=w.groupby('arm')
        print('\nways that stand out, number of worlds');print(w.groupby(['arm','ways']).size().unstack(fill_value=0).to_string())
        print('\nmeans');print(g.mean(numeric_only=True).drop(columns=['seed']).T.round(3).to_string())
        P=lambda a,c:w[w.arm==a].sort_values('seed')[c].to_numpy()
        print('\nown parts against real kinds, minus the same parts turned at random');[print('  ',a.ljust(9),ci(P(a,'match')-P(a,'match_any_turn'))) for a in w.arm.unique()]
        print('\nhow much of what changes with eyes shut is a drift or turn: sheet minus');[print('  ',a.ljust(9),ci(P('sheet','share')-P(a,'share'))) for a in w.arm.unique() if a!='sheet']
        s=w[w.arm=='sheet'];print('\nafter thirty more stretches in which the new kind takes part: ways that stand out',s.later_ways.value_counts().sort_index().to_dict());print('   error with the new kind, before minus after  ',ci(s.before_new-s.later_new));print('   error with all three, before minus after     ',ci(s.before_three-s.later_three))
if __name__=='__main__':f=sys.argv[1:];main([x for x in f if 'watch' not in x],next((x for x in f if 'watch' in x),None))
