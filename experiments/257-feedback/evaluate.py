from feedback import *
def trial(pair):
    seed,kind=pair
    rows=[]
    cases=[('fixed',s) for s in (0,.01,.02,.05,.1,.14)]+[(m,.14) for m in ['learn','oracle','frozen','shuffle','mean']]
    if kind=='uniform':cases=[('fixed',.14),('learn',.14),('mean',.14)]
    for m,s in cases:
        out,c=run(seed,kind,m,s,record=m=='learn' and seed==11)
        rows.extend(out)
        if len(c):np.save(f'{kind}.npy',c)
    return rows
if __name__=='__main__':
    with Pool(3) as p:out=p.map(trial,[(seed,k) for seed in range(11,27) for k in ['bands','patches','uniform']],chunksize=1)
    with open('results.csv','w') as f:
        w=csv.writer(f);w.writerow('seed kind mode rate phase t error edge interior same different'.split())
        for v in out:w.writerows(v)
