import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);O=list(d.arm.unique());B='whole' if 'whole' in O else O[0]
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(317).integers(len(v),size=(5000,len(v)))
    return f'{v.mean():6.2f} [{np.percentile(v[i].mean(1),2.5):.2f}, {np.percentile(v[i].mean(1),97.5):.2f}] above 0 in {(v>1e-9).sum()} of {len(v)}'
e=d[d.moment>0];z=d[d.moment==0];M={}
M['whole life']=e.groupby(['arm','seed']).score.mean()
M['learns A']=e[(e.season==1)&e.thing.isin(['A','A_other'])&(e.moment==60)].groupby(['arm','seed']).score.mean()
M['learns B']=e[(e.season==2)&(e.thing=='B')&(e.moment==60)].groupby(['arm','seed']).score.mean()
M['C after season 1']=z[(z.season==2)&z.thing.isin(['C1','C2'])].groupby(['arm','seed']).score.mean()
M['C, first meeting']=z[(z.season==3)&z.thing.isin(['C1','C2'])].groupby(['arm','seed']).score.mean()
M['C, over season 3']=e[e.season==3].groupby(['arm','seed']).score.mean()
M['A, on return']=z[(z.season==4)&(z.thing=='A')].groupby(['arm','seed']).score.mean()
M['A, over season 4']=e[(e.season==4)&(e.thing=='A')].groupby(['arm','seed']).score.mean()
M=pd.DataFrame(M);print(M.groupby('arm').mean().reindex(O).round(2).to_string())
print('\nTime spent');print(d.groupby('arm')[['real','noise','quiet']].mean().reindex(O).round(2).to_string())
print('\nPaired by world, mean [95% interval]')
for c in('whole life','C, first meeting','C, over season 3','A, over season 4'):
    print(c)
    for w in('r24','r16','faint','r24_places'):
        for k in('worth','weakest'):
            if w+'_'+k in O:print('  ',(w+': '+k+' minus equal').ljust(34),ci(M[c][w+'_'+k]-M[c][w+'_equal']))
