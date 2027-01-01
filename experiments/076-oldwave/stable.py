from predict import *
def spectrum(S):
    A=np.zeros((N,N))
    for (dy,dx),w in zip(SPACE,S.mean((0,1))[:,2]):A[dy,dx]=w
    return np.fft.fft2(A).real
def stable(U,S,w,A,B,mode):
    a,b,h=w
    k=spectrum(S)
    b=np.clip(b,-1,0)
    # real modal recurrence. Both roots have magnitude <=1 except roundoff
    first=np.clip(a+h*k,-1+b+.00001,1-b-.00001)
    prev,cur=np.fft.fft2(U[:,0]),np.fft.fft2(U[:,1])
    power=np.mean(abs(np.fft.fft2(A))**2,axis=(0,1))
    noise=np.mean(abs(np.fft.fft2(A-B))**2)/2
    q=np.fft.fftfreq(N)*N;radius=q[:,None]**2+q[None,:]**2
    reliable=power>max(5*noise,power.max()*1e-6)
    mask=radius<=np.max(radius[reliable],initial=0)
    for t in range(12):prev,cur=cur,first*cur+b*prev
    return np.fft.ifft2(cur*(mask if mode=='band' else 1)).real
def trial(seed):
    T,p,I,q,S,G=learn(seed)
    out=[];dt=.15
    fixed=reg(waves(seed*400+301,.15,2)[0],None,S,False)
    for name,speed,band in [('familiar',1,(1,3.4)),('changed',1.5,(1,3.4)),('fine',1,(3.5,5.5))]:
        for noise,correlation in [(0.,0.),(.02,0.),(.02,.9)]:
            rng=np.random.default_rng(8800+seed)
            def sensors(f):
                e=rng.normal(size=f.shape)
                return f+noise*e,f+noise*(correlation*e+np.sqrt(1-correlation**2)*rng.normal(size=e.shape))
            A,B=sensors(waves(9080+seed,dt,3,speed,band,70)[0])
            F=waves(9450+seed,dt,3,speed,band,45)
            C,E=sensors(F[0])
            for law,w in [('fixed',fixed),('single',reg(A,None,S,False)),('paired',reg(A,B,S,True))]:
                for mode in ['bound','band']:
                    pred=stable(C,S,w,A,B,mode)
                    out.append([seed,name,noise,correlation,law,mode,rel(pred,F[0,:,13]),spectrum(S).max()])
                    if seed==0 and name=='changed' and noise==.02 and correlation==0:
                        np.savez(law+mode+'.npz',pred=pred[0],actual=F[0,0,13],start=C[0,1])
    return out
if __name__=='__main__':
 with Pool(6) as pool:rows=sum(pool.map(trial,range(12)),[])
 with open('stable.csv','w') as f:
    w=csv.writer(f);w.writerow('seed condition noise correlation law method forecast max_symbol'.split());w.writerows(rows)
 for key in sorted(set(tuple(r[1:4]) for r in rows)):
    v=np.array([r[6] for r in rows if tuple(r[1:4])==key]).reshape(12,6)
    print(key,v.mean(0).round(5))
