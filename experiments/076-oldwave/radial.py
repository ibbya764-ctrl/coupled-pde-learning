from stable import *
def radial(U,A,B,kind):
 # estimate mode recurrence from earlier observations of a different set of waves
 x=np.fft.fft2(A);y=np.fft.fft2(B)
 q=np.fft.fftfreq(N)*N;r=q[:,None]**2+q[None,:]**2
 P=(x[:,1:-1]*np.conj(y[:,1:-1])).real.mean((0,1))
 R=((x[:,2:]+x[:,:-2])*np.conj(y[:,1:-1])).real.mean((0,1))
 power=(abs(x)**2).mean((0,1));noise=np.mean(abs(x-y)**2)/2
 good=power>max(5*noise,power.max()*1e-6)
 control=np.zeros_like(P)
 for radius in np.unique(r[good]):
    s=(r==radius)&good
    if kind=='shell':control[r==radius]=R[s].sum()/P[s].sum()
    else:control[s]=R[s]/P[s]
 prev,cur=np.fft.fft2(U[:,0]),np.fft.fft2(U[:,1])
 supported=control!=0
 for _ in range(12):prev,cur=cur,np.clip(control,-1.99999,1.99999)*cur-prev
 return np.fft.ifft2(cur*supported).real
def compare(seed):
    out=[]
    for name,speed,band in [('familiar',1,(1,3.4)),('changed',1.5,(1,3.4)),('fine',1,(3.5,5.5))]:
        for noise,correlation in [(0.,0.),(.02,0.),(.02,.9)]:
            rng=np.random.default_rng(8800+seed)
            def sensors(f):
                e=rng.normal(size=f.shape)
                return f+noise*e,f+noise*(correlation*e+np.sqrt(1-correlation**2)*rng.normal(size=e.shape))
            A,B=sensors(waves(9080+seed,.15,3,speed,band,70)[0])
            F=waves(9450+seed,.15,3,speed,band,45)
            C,E=sensors(F[0])
            for kind in ['shell','independent']:
                pred=radial(C,A,B,kind)
                out.append([seed,name,noise,correlation,kind,rel(pred,F[0,:,13])])
    return out
if __name__=='__main__':
 rows=sum([compare(seed) for seed in range(12)],[])
 with open('radial.csv','w') as f:
    w=csv.writer(f);w.writerow('seed condition noise correlation mode forecast'.split());w.writerows(rows)
 for key in sorted(set(tuple(r[1:4]) for r in rows)):
    v=np.array([r[5] for r in rows if tuple(r[1:4])==key]).reshape(12,2)
    print(key,v.mean(0).round(5))
