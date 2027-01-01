import csv,sys,numpy as np
from collections import defaultdict
def read(f):
    D=defaultdict(dict)
    for r in csv.DictReader(open(f)):D[r['experiment'],r['arm'],r['metric']][int(r['seed'])]=float(r['value'])
    return {k:np.array([v[s] for s in sorted(v)]) for k,v in D.items()}
def ci(d):
    i=np.random.default_rng(301).integers(len(d),size=(5000,len(d)))
    return [round(float(x),3) for x in (d.mean(),*np.percentile(d[i].mean(1),[2.5,97.5]))]+[int((d>0).sum())]
if __name__=='__main__':
    D=read(sys.argv[1]);seen=[]
    for e,a,_ in D:
        if (e,a) in seen:continue
        seen.append((e,a));print(e,a.ljust(24),' '.join(f'{m}={v.mean():.3f}' for (x,y,m),v in D.items() if (x,y)==(e,a)))
    print('\nPaired differences: mean, 95% bootstrap low, high, worlds positive of',len(D['E302','lived','own']))
    g=lambda a,m,e='E302':D[e,a,m]
    print('own minus other history      ',ci(g('lived','own')-g('lived','other')))
    for m in ['own','longest','journeys','reach1','reach8']:
        for a in ['naive','reversed_history','undirected','scrambled','swapped','passive']:print(f'{m}: lived minus {a}'.ljust(38),ci(g('lived',m)-g(a,m)))
    print('sync: energy_only minus jitter        ',ci(g('energy_only','sync','E301')-g('lived','sync')))
    print('own: jitter minus energy_only         ',ci(g('lived','own')-g('energy_only','own','E301')))
    for x in ['1','0.1','0.03','0.01']:
        print(f'E303 rate {x} kept: lived minus scrambled'.ljust(38),ci(g(f'lived_rate{x}@6000','kept','E303')-g(f'scrambled_rate{x}@6000','kept','E303')))
        for m in ['own','longest']:print(f'E303 rate {x} {m}: end minus start'.ljust(38),ci(g(f'lived_rate{x}@6000',m,'E303')-g(f'lived_rate{x}@0',m,'E303')))
    for a in ['only_A','naive']:print(f'E304 novel: both minus {a}'.ljust(38),ci(g('both','novel','E304')-g(a,'novel','E304')))
    print('E304 both: lived minus novel          ',ci(g('both','lived','E304')-g('both','novel','E304')))
