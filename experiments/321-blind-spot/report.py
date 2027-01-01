import pandas as pd,numpy as np,sys
d=pd.concat([pd.read_csv(f) for f in sys.argv[1:]]);d['who']=d.arm+d.tell.map({'raw':'','relation':' (relations)','none':' (silent)'});d['case']=d.change+d.share.map(lambda x:f' {x:.0%}' if x else '');pd.set_option('display.width',220)
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(321).integers(len(v),size=(5000,len(v)));return f'{v.mean():6.2f} [{np.percentile(v[i].mean(1),2.5):.2f}, {np.percentile(v[i].mean(1),97.5):.2f}] above 0 in {(v>1e-9).sum()} of {len(v)}'
N=dict(hit='Clock still wrong in parts that drifted (1 = nothing corrected)',healthy='Clock moved in parts that were right (0 = left alone)',first='Error on meeting a familiar thing for the first time since the change, after at least 4 others',lesson_own='Error on a lesson not met since before the change',lesson_raw='Lesson told in raw times',lesson_translated='Lesson told in raw times, translated between parts',lesson_relation='Lesson told as a relation')
for g in('known','unknown'):
    print(f'\n===== How its own clock responds to adjustment: {g}')
    for c,n in N.items():print('\n'+n);print(d[d.gains==g].pivot_table(index='case',columns='who',values=c,sort=False).round(2).T.to_string())
print('\nPaired by world, mean [95% interval]')
def V(g,case,who,c):return d[(d.gains==g)&(d.case==case)&(d.who==who)].sort_values('seed')[c].to_numpy()
for lab,g,case,a,b,c in[('unmet things: separate minus no_deep','known','drift 100%','separate','no_deep','first'),('unmet things: separate_fast minus no_deep','known','drift 100%','separate_fast','no_deep','first'),('old lesson: separate minus no_deep','known','world','separate','no_deep','lesson_own'),
    ('unmet things: no_deep minus compare','known','drift 25%','no_deep','compare','first'),('blame under slower world: persist minus compare','known','world','persist','compare','healthy'),
    *[(f'drifted parts, {s}: average minus compare','known',f'drift {s}','average','compare','hit') for s in('25%','50%','75%','100%')],*[(f'healthy parts, {s}: average minus compare','known',f'drift {s}','average','compare','healthy') for s in('25%','50%','75%')],
    ('relay, drifted parts: average minus compare','known','relay 100%','average','compare','hit'),('relay: lesson translated, no_deep minus compare','known','relay 100%','no_deep','compare','lesson_translated'),('relay: lesson translated, average minus compare','known','relay 100%','average','compare','lesson_translated'),
    ('relay: lesson raw translated minus relation (no_deep)','known','relay 100%',None,None,None),('unknown knob, 25%: healthy, average_earned minus compare_earned','unknown','drift 25%','average_earned','compare_earned','healthy'),('unknown knob, 75%: healthy, average_earned minus compare_earned','unknown','drift 75%','average_earned','compare_earned','healthy'),
    ('known knob, 25%: drifted, earned minus free (compare)','known','drift 25%','compare_earned','compare','hit'),('unknown knob, 25%: drifted, 1 minus compare_earned','unknown','drift 25%','no_deep','compare_earned','hit')]:
    print(lab.ljust(68),ci(V(g,case,a,c)-V(g,case,b,c)) if a else ci(V(g,case,'no_deep','lesson_translated')-V(g,case,'no_deep','lesson_relation')))
