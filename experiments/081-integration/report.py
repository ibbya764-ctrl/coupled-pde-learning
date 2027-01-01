from summary import *
z=load('confirm')
for world in ['matched','flux','analytic']:
 def arr(m):
    return z[(z['episode']>=4)&(z['world']==world)&(z['model']==m)]
 def mean(m):
    return arr(m)['error'].reshape(24,-1).mean(1)
 print(world)
 for m in ['global','local','equal_steps','smooth','edges','single','full','8bit','4bit']:
    delta=100*(mean(m)-mean('full'))
    ci=np.percentile(np.random.default_rng(526).choice(delta,(10000,24)).mean(1),[2.5,97.5])
    print(m,round(100*mean(m).mean(),3),sum(delta>0),ci.round(3),round(arr(m)['reused'].mean(),3),round(arr(m)['size'][11::12].mean(),2))
