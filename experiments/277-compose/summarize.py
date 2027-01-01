import csv,numpy as np
def groups(name):
    rows=list(csv.DictReader(open(name+'.csv')))
    for reflect in ('False','True'):
        for amp in ('False','True'):
            r=[x for x in rows if x['reflection']==reflect and x['varying']==amp]
            if not r:continue
            yield reflect,amp,{k:np.array([float(x[k]) for x in r]) for k in r[0] if k not in ['reflection','varying']}
if __name__=='__main__':
    for name in ('results','direct'):
        for ref,amp,r in groups(name):
            print(name,ref,amp,len(r['seed']))
            print(' '.join('%s %.2f'%(k,v.mean()) for k,v in r.items() if k!='seed'))
            for var in (['linear','local','shuffle','sequential'] if name=='direct' else ['sequential','meanCode']):
                diff=r[var]-r['merged']
                print(var,'minus merged',np.round([diff.mean(),*np.percentile(diff[np.random.default_rng(277).integers(len(diff),size=(5000,len(diff)))].mean(1),[2.5,97.5]),sum(diff>0)],3))
