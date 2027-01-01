import numpy as np,matplotlib.pyplot as plt,glob,csv
def read(i,dt):
 a,b=[np.loadtxt('%s%d_%s.csv'%(name,i,dt),delimiter=',',skiprows=1) for name in ('trials','alt')]
 assert np.allclose(a[:,:7],b[:,:7])
 return np.c_[a,b[:,7:]].reshape(4,30,-1)
names=['None','Broad','Trace','Feedback','Frozen','Fast','Local']
A=np.stack([read(i,.04) for i in range(12)])
B=np.stack([read(i,.02) for i in range(2)])
print('dt',abs(A[:2,:,:,5:]-B[:,:,:,5:]).mean(),abs(A[:2,:,:,5:]-B[:,:,:,5:]).max())
windows={'initial':(0,4),'settled':(4,12),'first':(12,13),'switch':(12,16),'relearned':(16,24),'random probes':(24,30),'all training':(0,24)}
with open('means.csv','w') as f:
 w=csv.writer(f);w.writerow(['window','seed']+names)
 for name,(l,h) in windows.items():
    x=A[:,:,l:h,5:].mean((1,2))
    print(name,x.mean(0).round(3),'vs trace wins',(x<x[:,2,None]).sum(0))
    for i,row in enumerate(x):w.writerow([name,i,*row])
print('cue0',A[0,0,[0,12],3])
fig,ax=plt.subplots(1,4,figsize=(10,2.7),layout='constrained')
for a,e,title in zip(ax,[11,12,15,23],['Before reversal','After 1 new trial','After 4','After 12']):
 g=np.load('map%d_0.04.npy'%e)
 a.imshow(g,cmap='inferno',vmin=0,vmax=1)
 a.scatter(32,32,marker='+',color='cyan');a.set_title(title);a.axis('off')
fig.savefig('memory.png',dpi=165)
for name,(l,h) in windows.items():
 x=A[:,:,l:h,5:].mean((1,2))
 print(name,'paired feedback-trace, local-trace, local-fast, local-broad, local-frozen')
 for j,k in [(3,2),(6,2),(6,5),(6,1),(6,4)]:
    diff=x[:,j]-x[:,k]
    lo,hi=np.quantile(diff[np.random.default_rng(21).integers(12,size=(10000,12))].mean(1),[.025,.975])
    print(np.round([diff.mean(),lo,hi],3))
print('match rate',np.mean(A[:,:,:24,3]==A[:,:,:24,4]))
