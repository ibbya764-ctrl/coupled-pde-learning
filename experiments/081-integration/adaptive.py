from confirm import *
def mix(f,edge,smooth):
    # Before updating either store, fit the first six observed frames
    prefix=f[:,:6]; candidates=np.stack([reinforce(prefix),fit(prefix)])
    x,y=prefix[0,-2],prefix[0,-1]
    risk=0
    for i in range(4):
        x,y=y,2*y-x+candidates*lap(y)
        risk=risk+(y-f[0,6+i])**2
    a,b=heat(risk,5)
    g=b/(a+b+1e-10)
    h=b.mean()/(a.mean()+b.mean()+1e-10)
    return {'soft':edge*g+smooth*(1-g),'global_gate':edge*h+smooth*(1-h),'choose':edge if h>.5 else smooth,'mid':(edge+smooth)/2},g
def trial2(seed):
    rows=[]
    for kind in ['analytic','matched','flux']:
        rng=np.random.default_rng(166000+seed)
        seq=sum([list(rng.permutation(4)) for _ in range(4)],[])
        archives={k:Archive(8) for k in ['edges','smooth','soft','global_gate','choose','mid']}
        for ep,k in enumerate(seq):
            F=alternate(rng,k,22,kind)
            f=F[:,:10]+rng.normal(0,.035,F[:,:10].shape)
            e,s=reinforce(f),fit(f)
            mixed,g=mix(f,e,s)
            for label,d in dict(edges=e,smooth=s,**mixed).items():
                m,reused=archives[label].use(f,d)
                for keep in [0,1]:
                    result=m if keep else d
                    pred=roll(f,result)
                    rows.append([seed,kind,ep,k,label,keep,rel(pred,F[:,-1]),g.mean(),reused])
                    if seed==0 and ep>=12 and k==2 and keep and label in ('edges','smooth','soft'):
                        np.savez('adaptive_'+kind+'_'+label+'.npz',d=m,target=F[0,-1],pred=pred[0],g=g)
    return rows
if __name__=='__main__':
 with Pool(8) as pool:rows=sum(pool.map(trial2,range(24)),[])
 with open('adaptive.csv','w') as f:
    wr=csv.writer(f);wr.writerow('seed world episode kind model memory error gate_mean reused'.split());wr.writerows(rows)
 for k in ['edges','smooth','soft','global_gate','choose','mid']:
    for keep in [0,1]:
        print(k,keep,[round(100*np.mean([r[6] for r in rows if r[4]==k and r[5]==keep and r[2]>=4 and r[1]==kind]),3) for kind in ['matched','flux','analytic']])
