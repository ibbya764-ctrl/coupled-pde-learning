import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);pd.set_option('display.width',200)
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(314).integers(len(v),size=(5000,len(v)))
    return f'{v.mean():6.2f} [{np.percentile(v[i].mean(1),2.5):.2f}, {np.percentile(v[i].mean(1),97.5):.2f}] above 0 in {(v>0).sum()} of {len(v)}'
v=d[d.part=='variety'];r=d[d.part=='room'];x=d[d.part=='mixed']
print('VARIETY. 24 journeys met, spread over J relatives. Scores are (prepared - false)/7.')
for c in('known','relative','stranger_false'):print('\n'+c);print(v.groupby(['kind','J'])[c].mean().unstack().round(2).to_string())
print('\nROOM. Six journeys, 48 met.')
for c in('known','relative','place','pattern'):print('\n'+c);print(r.groupby(['family','kind','reach','room'])[c].mean().unstack().round(2).to_string())
print('\nMIXED. Three relatives beside three loners, 48 met.')
for c in('kin','loners','relative'):print('\n'+c);print(x.groupby(['kind','room'])[c].mean().unstack().round(2).to_string())
V=lambda k,J,c='relative':v[(v.kind==k)&(v.J==J)].sort_values('seed')[c].to_numpy()
R=lambda f,k,m,c='known',e=16.:r[(r.family==f)&(r.kind==k)&(r.room==m)&(r.reach==e)].sort_values('seed')[c].to_numpy()
M=lambda k,m,c:x[(x.kind==k)&(x.room==m)].sort_values('seed')[c].to_numpy()
w=d[d.part=='rate'];print('\nRATE of pattern learning (0.1 above). Score on a new relative');print(w.groupby(['kind','J','rate']).relative.mean().unstack().round(2).to_string())
w=d[d.part=='unrelated'];print('\nUNRELATED. Six journeys with nothing in common, 48 met')
for c in('known','stranger_false'):print('\n'+c);print(w.groupby(['kind','room'])[c].mean().unstack().round(2).to_string())
U=lambda k,m,c='known':w[(w.kind==k)&(w.room==m)].sort_values('seed')[c].to_numpy()
print('\nPaired by world, mean [95% interval]')
for n,z in [('relative: six varied minus one repeated',V('awake',6)-V('awake',1)),('relative: one repeated + replay minus awake',V('replay',1)-V('awake',1)),('relative: one + replay minus one awake twice',V('replay',1)-V('awake_twice',1)),
 ('relative: six minus one, no blocking',V('no_blocking',6)-V('no_blocking',1)),('known, kin, room 12: both minus place',R('kin','both',12)-R('kin','place',12)),('known, strangers, room 24: both minus place',R('strangers','both',24)-R('strangers','place',24)),
 ('known, strangers, free: both minus place',R('strangers','both',np.inf)-R('strangers','place',np.inf)),('relative, kin: room 12 minus free',R('kin','both',12,'relative')-R('kin','both',np.inf,'relative')),
 ('relative: two varied + vivid minus awake',V('vivid',2)-V('awake',2)),('relative: one repeated, no blocking minus awake',V('no_blocking',1)-V('awake',1)),('unrelated, free: known, vivid minus awake',U('vivid',np.inf)-U('awake',np.inf)),('unrelated, free: false on a stranger, vivid minus awake',U('vivid',np.inf,'stranger_false')-U('awake',np.inf,'stranger_false')),
 ('mixed, room 16: kin minus loners',M('both',16,'kin')-M('both',16,'loners'))]:print(n.ljust(48),ci(z))
