import csv,numpy as np
from itertools import permutations
seq=list(permutations(range(3)))
models=['last','position','transition','slow','fixed','adaptive','lookup','order_given']
columns=['accuracy','brier','broad','trace_hard','trace_plan','route_equal','route_hard','route_mix','route_plan','absolute_margin','fast_weight']
def kernels(m):
    # Gram of centered spatial images and of sum of successive tensor products
    u=m[:3].reshape(3,-1); u=u-u.mean(1,keepdims=True); u/=np.linalg.norm(u,axis=1,keepdims=True)
    g=u@u.T
    def gram(fn):
        K=np.array([[fn(i,j) for j in seq] for i in seq])
        s=np.sqrt(K.diagonal());return K/s[:,None]/s
    last=gram(lambda i,j:g[i[2],j[2]])
    pos=gram(lambda i,j:sum(g[a,b] for a,b in zip(i,j)))
    tr=gram(lambda i,j:sum(g[a,c]*g[b,d] for a,b in zip(i,i[1:]) for c,d in zip(j,j[1:])))
    sign=np.array([1 if (i[1]-i[0])%3==1 else -1 for i in seq])
    return np.stack([last,pos,tr,tr,np.eye(6),np.outer(sign,sign)])
def play(K,T,x,y,record=False):
    # online delta updates to predictions at all six possible inputs via kernel
    F=np.zeros((6,6)); eta=np.array([.45,.45,.45,.07,.45,.3])
    loss=np.zeros(2); out=[];pred=[]
    for i,k in zip(x,y):
        p=np.clip(.5+.5*F[:,i],0,1)
        weight=np.exp(-6*loss);weight/=weight.sum()
        prob=np.r_[p[:4],p[2:4].mean(),weight@p[2:4],p[4:]]
        pred.append(prob)
        idx=np.where(prob>.5,10,np.where(prob<.5,0,5))
        expected=T[:,0]+prob[:,None]*(T[:,1]-T[:,0])
        it=expected[:,1:12].argmin(1)+1
        ir=expected[:,12:].argmin(1)+12
        out.append(np.column_stack([.5+.5*np.sign(prob-.5)*(2*k-1),(prob-k)**2,
          np.full(8,T[0,k]),T[1+idx,k],T[it,k],np.full(8,T[17,k]),T[12+idx,k],
          T[12+np.rint(10*prob).astype(int),k],T[ir,k],np.abs(prob-.5),weight[0]*np.ones(8)]))
        loss=.85*loss+(p[2:4]-k)**2
        F+=(eta*(2*k-1-F[:,i]))[:,None]*K[:,:,i]
    return np.array(out),np.array(pred)
def main():
  records=[];summary=[]
  for seed in range(12):
    bank=np.load('bank%d_0.04.npz'%seed);K=kernels(bank['traces']);T=bank['times']
    with open('base/cycle%d_0.04.csv'%seed) as f:rows=[r for r in csv.DictReader(f) if r['model']=='fast']
    x=[seq.index(tuple(int(r[c]) for c in ('first','second','third'))) for r in rows]
    y=[int(r['actual'])//2 for r in rows]
    old,pred=play(K,T,x,y)
    for t in range(len(y)):
        for j,n in enumerate(models):records.append([seed,t,x[t],y[t],n,pred[t,j],*old[t,j]])
    rng=np.random.default_rng(seed+82419)
    for kind in ['original','variable','held_out','random']:
        vals=[]
        for rep in range(1 if kind=='original' else 12):
            if kind=='original':a=old
            else:
                n=96; xx=rng.integers(6,size=n)
                if kind=='held_out':
                    h=rep%6
                    xx[:95]=rng.choice([j for j in range(6) if j!=h],95)
                    xx[-1]=h
                flip=np.full(n,rng.integers(2))
                if kind=='variable':flip^=np.cumsum(rng.random(n)<.04)%2
                yy=np.array([int((seq[i][1]-seq[i][0])%3==1) for i in xx])^flip^(rng.random(n)<.15)
                if kind=='random': yy=rng.integers(2,size=n)
                a,_=play(K,T,xx,yy)
                if kind=='held_out':a=a[-1:]
            vals.append(a.mean(0))
        for j,n in enumerate(models):summary.append([kind,seed,n,*np.mean(vals,axis=0)[j]])
  for file,rows,head in [('events',records,['seed','step','sequence','target','model','p']),('means',summary,['task','seed','model'])]:
    with open(file+'.csv','w') as f:
        w=csv.writer(f); w.writerow(head+columns); w.writerows(rows)
  for name in ['original','variable','held_out','random']:
    print(name)
    for n in models:
        print(n,np.mean([r[3:12] for r in summary if r[0]==name and r[2]==n],0).round(3))
if __name__=='__main__':main()
