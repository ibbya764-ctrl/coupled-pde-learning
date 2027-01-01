import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);d['net']=d.prepared-d['false']
def ci(x):
    x=np.asarray(x,float);i=np.random.default_rng(306).integers(len(x),size=(5000,len(x)))
    return f'{x.mean():.2f} [{np.percentile(x[i].mean(1),2.5):.2f}, {np.percentile(x[i].mean(1),97.5):.2f}]'
def first(q,c):
    """Passes until c holds, counted per world. One more than the phase length if never."""
    n=q['pass'].max()+1;return q.groupby('seed').apply(lambda g:next((int(r['pass'])+1 for _,r in g.iterrows() if c(r)),n+1),include_groups=False)
print('Per pass, 16 sites. net = prepared touches minus false expectations.')
for m in d.miss.unique():
    N={}
    for a in d.arm.unique():
        q=d[(d.miss==m)&(d.arm==a)];p=[q[q.phase==k] for k in range(3)]
        N[a]=q[q.phase>0].groupby('seed').net.mean()
        print(f'miss {m} {a:22s} net A,B,A',*[f"{x.net.mean():6.2f}" for x in p],'| false on last 5 of B',f"{p[1][p[1]['pass']>4]['false'].mean():5.2f}",
          '| passes to prepare 14: first A',f"{first(p[0],lambda r:r.prepared>=14).mean():.2f}",'return A',f"{first(p[2],lambda r:r.prepared>=14).mean():.2f}")
    for a in N:
        if a!='release_repeated':print(f'   net after change, release_repeated minus {a:22s}',ci(N['release_repeated']-N[a]),'better in',int((N['release_repeated']>N[a]).sum()),'of',len(N[a]))
    q=d[(d.miss==m)&(d.arm=='release_repeated')]
    print('   savings, first minus return',ci(first(q[q.phase==0],lambda r:r.prepared>=14)-first(q[q.phase==2],lambda r:r.prepared>=14)))
