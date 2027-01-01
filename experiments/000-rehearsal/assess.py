import numpy as np, csv,matplotlib.pyplot as plt
def load(n,dt):
    return np.stack([np.load('seed%d_%g.npz'%(i,dt))['times'] for i in range(n)])
A=load(12,.04)
print('max',A.max(),'omissions direct',np.mean(A[:,0,0,:]<32),'min',A[:,0].min())
def summary(a):
    right=a[:,:,np.eye(4,dtype=bool)].mean(2)
    wrong=a[:,:,~np.eye(4,dtype=bool)].mean(2)
    print('matched',right.mean(0),'wrong',wrong.mean(0),'chance',a.mean((0,2,3)))
    print('break even',(wrong[:,1].mean()-right[:,2].mean())/(wrong[:,1]-right[:,1]).mean())
    print('benefit range',np.ptp(right[:,2]-right[:,1]),(right[:,2]-right[:,1]).min(),(right[:,2]-right[:,1]).max())
summary(A)
summary(load(2,.02)); summary(A[:2])
with open('arrivals.csv','w') as f:
    out=csv.writer(f);out.writerow(['geometry','forecast','event','none','specific','broad','shift','direct'])
    for i,j,k in np.ndindex(12,4,4):out.writerow([i,j,k,*A[i,:,j,k]])
# Agents learn forecast by cue counts. One agent estimates latency with randomized exploration.
# Only the chosen outcome updates the gate. Other outcomes are logged for external comparison.
rows=[]
for seed,a in enumerate(A):
    for rep in range(20):
        rng=np.random.default_rng(1000+seed*20+rep)
        mapping=rng.permutation(4)
        counts=np.zeros((4,4))
        estimate=np.array([18.,18.])
        for phase,p in enumerate([.85,.25,.85]):
            for t in range(600):
                c=rng.integers(4)
                truth=mapping[c] if rng.random()<p else (mapping[c]+rng.integers(1,4))%4
                pred=counts[c].argmax()
                arm=rng.integers(2) if rng.random()<.2 else estimate.argmin()
                costs=a[[2,1],pred,truth]
                estimate[arm]+=.055*(costs[arm]-estimate[arm])
                counts[c,truth]+=1
                if t>=200:rows.append([phase,seed,rep,pred==truth,arm,*costs,costs[arm]])
rows=np.array(rows)
v=rows.reshape(12,20,3,400,8).mean(3)
np.savetxt('feedback.csv',v.reshape(-1,8),delimiter=',',header='phase,seed,rep,accuracy,specific_fraction,broad,specific,adaptive')
print(v.mean((0,1)))
fig,ax=plt.subplots(1,3,figsize=(12,4),layout='constrained')
d=np.load('seed0_0.04.npz')
for k,img,title in [(0,d['D'],'Original conductivity'),(1,d['trace'][0],'Trace from an eastern pulse')]:
    ax[k].imshow(img,cmap='magma');ax[k].axis('off');ax[k].set_title(title);ax[k].scatter([32,48],[32,32],c=['cyan','white'],s=25)
x=np.linspace(0,1);a=A.mean(0);right=a[1].diagonal().mean();wrong=a[1][~np.eye(4,dtype=bool)].mean()
ax[2].plot(x*100,right*x+wrong*(1-x),label='Specific',lw=3)
for i,n in [(2,'Broad'),(0,'None')]:ax[2].axhline(a[i].mean(),label=n,ls='--')
ax[2].set(xlabel='Correct forecasts (%)',ylabel='Mean arrival time',title='Expected response time')
ax[2].legend();fig.savefig('rehearsal.png',dpi=155)
