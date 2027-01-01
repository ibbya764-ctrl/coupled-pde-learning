from report import *
rng=np.random.default_rng(225)
def compare(a,b):
    x=100*(a-b)
    print(x.mean().round(4),sum(x>0),np.percentile(x[rng.integers(16,size=(5000,16))].mean(1),[2.5,97.5]).round(4))
show('results');show('response')
d={**load('results'),**load('response')}
for a,b in [('previous','half_blend'),('competitive','rate1'),('half_blend','bank_blend'),('half_blend','fast_blend')]:
    print(a,'minus',b);compare(d[a][:,0],d[b][:,0])
L=list(csv.DictReader(open('physical_scores.csv')))
for mode in dict.fromkeys(x['mode'] for x in L):print(mode,100*np.mean([float(x['wave']) for x in L if x['mode']==mode]))
s=np.loadtxt('trust.csv',skiprows=1,delimiter=',')
print('trust',s.mean(0));compare(s[:,1],s[:,3])
print('incidence')
print(np.mean([np.load(f'mixed{i}.npz')['change'][16:].mean() for i in range(1,17)]))
