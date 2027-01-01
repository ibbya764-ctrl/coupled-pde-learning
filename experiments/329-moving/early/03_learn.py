# A quick check made before the plan for E329. Small, and not evidence. Can "run ahead, compare, adjust" find the rule from a few touches, and how long does it take from nothing?
import numpy as np,time
from multiprocessing import Pool
N=16;M=256;NOISE=.4;y,x=np.divmod(np.arange(M),N);R=.97
k=np.minimum(np.arange(N),N-np.arange(N));g=np.exp(-k**2/2/1.8**2);g1=np.fft.ifft(np.maximum(np.fft.fft(g).real,1e-4)).real;g1/=g1[0]
S=np.outer(g1,g1)[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]+1e-4*np.eye(M);CH=np.linalg.cholesky(S)
DIR=[(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)];NB=np.stack([np.ravel((y-dy)%N*N+(x-dx)%N) for dx,dy in DIR])
RULES={'stays':(0,1.),'along':(1,1.),'across':(3,1.),'stays, flips':(0,-1.),'along, flips':(1,-1.),'along and across':(5,1.)}
# the sheet's own short links, as in E324: correction flows to neighbours and leaks
kh=2-2*np.cos(2*np.pi*np.fft.fftfreq(N));C=np.fft.ifft2(1/(.15+1.*kh[None,:]+1.*kh[:,None])).real;C=C/C[0,0];C=C[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]
def f(a):
    w,true,T,eta,how=a;r=np.random.default_rng([w,T]);i,sg=RULES[true];v=CH@r.normal(0,1,M);m=np.zeros(M);K=np.zeros(9);FF=np.eye(9)*20.;FT=np.zeros(9);e_=[];P=1.
    if how=='told':K[i]=R*sg
    for t in range(240):
        at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,T);F=m[NB];pred=K@F                       # run ahead
        e_.append(np.sqrt(np.mean((pred-v)**2)));s=z-pred[at]                                          # compare
        P=np.clip(.9*P+.1*(np.mean(s*s)-NOISE**2),.05,1.)                                              # how wrong it has been lately
        G=P*C[:,at]@np.linalg.inv(P*C[np.ix_(at,at)]+NOISE**2*np.eye(T));new=pred+G@s                 # settle
        if how=='delta':K=K+eta*(F[:,at]@s)/(1e-3+np.sum(F[:,at]**2))                                  # adjust: joins that were active, by the surprise
        if how=='evidence':FF=FF*.995+F[:,at]@F[:,at].T;FT=FT*.995+F[:,at]@z;K=np.linalg.solve(FF,FT)
        m=new;v=R*sg*v[NB[i]]+np.sqrt(1-R*R)*(CH@r.normal(0,1,M))
    return true,T,eta,how,np.array(e_),K
if __name__=='__main__':
    t=time.time();arms=[('told',0),('delta',.1),('delta',.4),('delta',1.),('evidence',0)]
    with Pool(4) as p:res=p.map(f,[(w,k,T,eta,how) for k in RULES for T in(8,16) for how,eta in arms for w in range(8)],chunksize=4)
    B=[(0,5),(5,10),(10,20),(20,40),(40,80),(80,160),(160,240)]
    for T in(8,16):
        print(f'\n{T} touches of 256 a moment. Error on the next moment, by how long it has lived with the rule'.ljust(100),'moments',B)
        for how,eta in arms:
            for tr in(RULES if how in('told','evidence') else ['along','along, flips']):
                E=np.mean([e for a,b,c,h,e,_ in res if a==tr and b==T and h==how and c==eta],0);print('  ',how.ljust(9),str(eta).ljust(4),tr.ljust(17),*[f'{E[i:j].mean():6.2f}' for i,j in B])
    print('\nwhat it came to believe after 240 moments, along+flips, 16 touches (stays, along, back, across, ...)');print(np.round(np.mean([K for a,b,c,h,e,K in res if a=='along, flips' and b==16 and h=='evidence'],0),2));print(round(time.time()-t),'s')
