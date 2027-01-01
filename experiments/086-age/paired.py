from report import *
z=read('confirm_age')
table(z)
for s in np.unique(z['world']):
 for m in ['fixed','sixcompact','growing','outcome']:
    a=subset(z,s,m)['error'].reshape(24,-1).mean(1)
    b=subset(z,s,'consolidate')['error'].reshape(24,-1).mean(1)
    ci=np.percentile(np.random.default_rng(51).choice(100*(a-b),(5000,24)).mean(1),[2.5,97.5])
    print(s,m,'minus consolidated',round((a-b).mean()*100,3),ci.round(3),np.sum(a>b))
