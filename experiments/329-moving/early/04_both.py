# A quick check made before the plan for E329. Small, and not evidence. Live with A, then B (lessons LEARNED from few touches), then meet a world that is A and B at once.
import numpy as np,time,itertools
from multiprocessing import Pool
N=16;M=256;NOISE=.4;y,x=np.divmod(np.arange(M),N);R=.97
k=np.minimum(np.arange(N),N-np.arange(N));g=np.exp(-k**2/2/1.8**2);g1=np.fft.ifft(np.maximum(np.fft.fft(g).real,1e-4)).real;g1/=g1[0]
S=np.outer(g1,g1)[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]+1e-4*np.eye(M);CH=np.linalg.cholesky(S)
DIR=[(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)];NB=np.stack([np.ravel((y-dy)%N*N+(x-dx)%N) for dx,dy in DIR])
RULE={'along':(1,0,1.),'across':(0,1,1.),'flips':(0,0,-1.),'back':(-1,0,1.)}
def compose(*n):dx=sum(RULE[i][0] for i in n);dy=sum(RULE[i][1] for i in n);sg=np.prod([RULE[i][2] for i in n]);return np.ravel((y-dy)%N*N+(x-dx)%N),sg
kh=2-2*np.cos(2*np.pi*np.fft.fftfreq(N));C=np.fft.ifft2(1/(.15+1.*kh[None,:]+1.*kh[:,None])).real;C=C/C[0,0];C=C[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]
def f(a):
    w,pair,T,arm=a;r=np.random.default_rng([w,T]);v=CH@r.normal(0,1,M);m=np.zeros(M);L=[];E=[];P=1.;ID=np.eye(9)[0]*R;who=[]
    for season,names in enumerate(((pair[0],),(pair[1],),pair)):
        q,sg=compose(*names);FF=np.eye(9)*20.;FT=np.zeros(9);K=np.zeros(9);bad={};n=160 if season<2 else 80;tr=np.zeros(9)
        if season==2 and arm=='one law':FF,FT,K=keep
        for t in range(n):
            at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,T);run=lambda u,J:J@u[NB];c={'new':run(m,K)}
            if season==2 and arm in('one at a time','together'):
                c['none']=R*m
                for i,J in enumerate(L):c[i]=run(m,J)
                if arm=='together':c['both']=run(run(m,L[0]),L[1])
            if season==2 and arm=='told':c={'told':R*sg*m[q]}
            for i,p in c.items():bad[i]=.85*bad.get(i,1.)+.15*np.mean((z-p[at])**2)
            use=min(c,key=lambda i:bad[i]) if season==2 else 'new';pred=c[use];s=z-pred[at]
            if season==2:E.append(np.sqrt(np.mean((pred-v)**2)));who.append(use)
            P=np.clip(.9*P+.1*(np.mean(s*s)-NOISE**2),.05,1.);G=P*C[:,at]@np.linalg.inv(P*C[np.ix_(at,at)]+NOISE**2*np.eye(T));F=m[NB];FF=FF*.995+F[:,at]@F[:,at].T;FT=FT*.995+F[:,at]@z;K=np.linalg.solve(FF,FT);m=pred+G@s;v=R*sg*v[q]+np.sqrt(1-R*R)*(CH@r.normal(0,1,M))
        L.append(K.copy());keep=(FF,FT,K)
    return pair,T,arm,np.array(E),np.mean([u=='both' for u in who[5:40]])
if __name__=='__main__':
    t=time.time();arms=('afresh','one law','one at a time','together','told');prs=[('along','flips'),('along','across'),('flips','across')]
    with Pool(4) as p:res=p.map(f,[(w,q,T,a) for q in prs for T in(8,16) for a in arms for w in range(16)],chunksize=4)
    B=[(0,3),(3,6),(6,12),(12,25),(25,50),(50,80)]
    for T in(8,16):
        print(f'\n{T} touches a moment. Error on the next moment in the NEW world, which is both at once. Moments',B)
        for q in prs:
            for a in arms:
                e=np.mean([e for b,c,d,e,_ in res if b==q and c==T and d==a],0);print('  ',' + '.join(q).ljust(16),a.ljust(14),*[f'{e[i:j].mean():6.2f}' for i,j in B],'  both awake' if a=='together' else '',f"{np.mean([u for b,c,d,_,u in res if b==q and c==T and d==a]):.0%}" if a=='together' else '')
    print(round(time.time()-t),'s')
