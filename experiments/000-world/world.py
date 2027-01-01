import numpy as np,csv
from multiprocessing import Pool
N=32
Y,X=np.indices((N,N))
off=np.arange(-4,5)
names=['plastic','fixed','rotated','uniform','decay','snapshot','velocity','locked']
def edges(d):
 return np.stack([(d+np.roll(d,-1,axis))/2 for axis in (1,0)])
def flux(u,g):
 fx=(np.roll(u,-1,2)-u)*g[:,0]
 fy=(np.roll(u,-1,1)-u)*g[:,1]
 return fx+fy-np.roll(fx,1,2)-np.roll(fy,1,1)
def select(score):
 z=np.zeros(score.size);z[np.argpartition(score.ravel(),-512)[-512:]]=1
 return z.reshape(score.shape)
def delta(a):return (a+16)%32-16
def run(seed):
 rng=np.random.default_rng(555+seed)
 d=np.load('base/prior/seed%d_0.04.npz'%seed)['D'].reshape(N,2,N,2).mean((1,3))
 original=select(edges(d)+rng.normal(0,.002,(2,N,N)))
 active=original.copy(); locked=active.copy();score=np.zeros_like(active)
 rows=[];morph=[]; maps=[original]; records=[]
 for trial in range(480):
    phase=trial//240
    if trial==240:locked=active.copy()
    zone=rng.integers(2)
    x=8+16*zone+rng.integers(-3,4); y=rng.integers(32)
    axis=zone^phase
    theta=axis*np.pi/2+rng.normal(0,.20)
    speed=rng.uniform(.62,1.02); curve=rng.uniform(-.08,.08)
    angles=theta+curve*np.arange(-7,6)
    steps=np.c_[np.cos(angles),np.sin(angles)]*speed
    loc=np.vstack([np.zeros(2),steps.cumsum(0)])
    loc-=loc[8].copy()
    # identical endpoints for two opposite velocities, update structure only after both
    g=.015+.177*np.stack([active,original,active[::-1],np.ones_like(active)*.25,locked])
    assert np.allclose(g.sum((1,2,3)),g[0].sum())
    g=np.insert(g,4,0,axis=0)
    coh=np.zeros_like(score)
    for sign in [1,-1]:
        tr=sign*loc
        u=np.zeros((6,N,N));last=u[0].copy()
        for t in range(14):
            if t<=8:
                dx,dy=tr[t]
                stimulus=np.exp(-.5*(delta(X-x-dx)**2+delta(Y-y-dy)**2)/.8**2)
            else:stimulus=0
            u+=flux(u,g)-.14*u+.5*stimulus
            if t<=8:
                # Lagged coactivity, symmetric with respect to traversal direction
                for k,a in enumerate([1,0]):
                    coh[k]+=last*np.roll(u[0],-1,a)+u[0]*np.roll(last,-1,a)
                last=u[0].copy()
        patch=u[:,(y+off[:,None])%32,(x+off)%32].reshape(6,-1)
        records.append((trial,sign,patch,tr))
    score=.975*score+coh
    if trial%5==4:
        active=select(score+1e-7*original)
        # local edge-orientation preference
        pref=[]
        for j in [0,1]:
            sub=active[:,:,4+16*j:13+16*j].sum((1,2))
            pref.append((sub[0]-sub[1])/max(1,sub.sum()))
        morph.append([seed,trial+1,*pref,1-(active*original).sum()/512])
    if trial in (239,479):maps.append(active.copy())
 if seed==0:np.savez('geometry.npz',maps=maps)
 features=np.stack([s[2] for s in records])
 paths=np.stack([s[3] for s in records])
 target=paths[:,-1]
 # Fit fixed decoder on first 120 pairs, evaluate without further labels
 cut=240;pred=[]
 for j in [0,1,2,3,4,5]:
    F=features[:,j]
    F=F-F[:cut].mean(0)
    F=F/np.sqrt((F[:cut]**2).sum(1).mean())
    b=F[:cut]
    pred.append(F@np.linalg.solve(b.T@b+.1*np.eye(b.shape[1]),b.T@target[:cut]))
 pred=np.stack(pred[:5]+[target*0,-5*paths[:,7],pred[5]],1)
 for n in range(cut,len(records)):
    # Chaser starts at disappearance, fixed speed cap, moves towards forecast for 5 steps
    p=pred[n];dest=p*np.minimum(1,5/np.maximum(1e-9,np.linalg.norm(p,axis=1)))[:,None]
    err=np.linalg.norm(p-target[n],axis=1)
    miss=np.linalg.norm(dest-target[n],axis=1)
    for j,name in enumerate(names):
        rows.append([seed,n//2+1,records[n][1],name,err[j],miss[j],int(miss[j]<=1),.5+.5*np.sign(p[j]@target[n])])
 for key,data in [('events',rows),('links',morph)]:
    with open(key+str(seed)+'.csv','w') as f:csv.writer(f).writerows(data)
 print(seed,flush=True)
if __name__=='__main__':
 with Pool(4) as pool:pool.map(run,range(12))
