import numpy as np,csv
def read(f):return list(csv.DictReader(open(f+'.csv')))
def extract(f,key,label):
    s=read(f)
    a=[]
    for z in s:
        if z.get('mode',z.get('method'))!=key or z.get('label',z.get('mask'))!=label:continue
        rec=float(z['recovered'])/float(z.get('hidden',1))
        a.append([float(z['error']),rec,float(z['wrong']),float(z.get('above',rec))])
    v=np.array(a).reshape(16,3,4);assert np.isfinite(v).all()
    print(label,f,key,'wave, recovered, wrong count, above .05',np.round(v.mean((0,1))*[100,100,1,100],3),'wave by type',np.round(v[:,:,0].mean(0)*100,3))
    return v.mean(1)
gen=np.random.default_rng(1102)
def interval(a,b):
    delta=100*(a[:,:2]-b[:,:2])
    print('diff',np.round(delta.mean(0),3),'CI',np.round(np.percentile(delta[gen.integers(16,size=(5000,16))].mean(1),[2.5,97.5],axis=0),3))
for lab in ['scatter','block']:
    a=extract('bridges','repair',lab)
    b=extract('continuous','continuous',lab)
    interval(a,b)
    extract('active','boundary',lab)
s=read('control')
for graph,k in dict.fromkeys((z['graph'],z['mode']) for z in s):
 print(graph,k,np.array([[float(a) for a in list(z.values())[3:]] for z in s if z['graph']==graph and z['mode']==k]).mean(0))
if __name__=='__main__':
 for lab in ['scatter','block']:
    rand=extract('pulse','random',lab)
    unc=extract('pulse','uncertain',lab)
    pulse=extract('pulse','pulse',lab)
    interval(rand,pulse);interval(unc,pulse)
for i in range(1,17):
 for kind in ('flat','curved','rough'):
    net=np.load(f'cache{i}{kind}.npz');p=net['perm']
    truth=np.stack([np.roll(np.arange(256).reshape(16,16),1,j).ravel() for j in range(2)])
    assert np.array_equal(p[net['ix']],truth[:,p])
print('All cached source indices match true shifts')
for mask in ('scatter','block'):
 for mode in ('weak','scalar','none'):
    x=np.array([float(z['error']) for z in read('sensitivity') if z['label']==mask and z['mode']==mode])
    print(mask,mode,len(x),np.isfinite(x).sum(),'finite, median finite error',np.median(x[np.isfinite(x)]) if np.isfinite(x).any() else None, 'mean',x.mean())
