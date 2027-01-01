from world import *
# continuous pursuit on the same torus. Sight depends on relative position and periodic occlusion.
def chase(seed):
 rng=np.random.default_rng(21121+seed)
 d=np.load('base/prior/seed%d_0.04.npz'%seed)['D'].reshape(N,2,N,2).mean((1,3))
 original=select(edges(d)+rng.normal(0,.002,(2,N,N)))
 act=original.copy();score=np.zeros_like(act);rows=[]
 for episode in range(60):
    # Each model has its own receptor, action and encounter history.
    g=.015+.177*np.stack([act,original,np.full_like(act,.25),np.zeros_like(act)])
    g[3]=0
    xy=rng.uniform(0,N,2); theta=rng.uniform(-np.pi,np.pi)
    heading=theta+np.cumsum(rng.normal(0,.19,64))
    path=(xy+np.cumsum(.85*np.c_[np.cos(heading),np.sin(heading)],axis=0))%N
    start=rng.uniform(-np.pi,np.pi)
    agent=np.tile((path[0]+6*np.array([np.cos(start),np.sin(start)]))%N,(6,1))
    u=np.zeros((4,N,N)); prev=agent.copy();vel=np.zeros_like(agent)
    seen=np.zeros(6,int);first=np.full(6,65);lost=np.zeros(6);dist=np.zeros(6)
    for t,pos in enumerate(path):
        gap=np.linalg.norm(delta(pos-agent),axis=1)
        visible=(gap<9)&(t%14<8)
        lost+=(gap>=9)
        dist+=gap
        first[(gap<=1)&(first==65)]=t
        old=u[0].copy()
        dx=delta(X-pos[0]);dy=delta(Y-pos[1])
        u+=flux(u,g)-.35*u+.5*visible[:4,None,None]*np.exp(-.5*(dx**2+dy**2)/.8**2)
        score*=.996
        if visible[0]:
            for k,a in enumerate([1,0]):
                score[k]+=old*np.roll(u[0],-1,a)+u[0]*np.roll(old,-1,a)
        if t%4==3:
            act=select(score+1e-7*act)
            g[0]=.015+.177*act
        # Estimate velocity from centroid of recent activity relative to current position.
        if any(visible[:4]):
            weights=u/u.sum((1,2),keepdims=True).clip(1e-9)
            v=-np.stack([(weights*q).sum((1,2)) for q in [dx,dy]],1)/( .65/.35 )
            vel[:4][visible[:4]]=v[visible[:4]]
        if visible[4] and seen[4]==t:vel[4]=delta(pos-prev[4])
        vel[seen==0]=0
        prev[visible]=pos;seen[visible]=t+1
        aim=prev+vel*np.minimum(8,(t+2-seen))[:,None]
        diff=delta(aim-agent)
        agent=(agent+diff*np.minimum(1,1.05/np.linalg.norm(diff,axis=1).clip(1e-8))[:,None])%N
    for j,name in enumerate(['plastic','fixed','uniform','decay','velocity','snapshot']):
        rows.append([seed,episode,name,dist[j]/64,lost[j]/64,first[j],int(first[j]<65)])
 with open('chase%d.csv'%seed,'w') as f:csv.writer(f).writerows(rows)
if __name__=='__main__':
 with Pool(4) as pool:pool.map(chase,range(12))
