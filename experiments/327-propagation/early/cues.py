"""Pilot only. After A then B, a new layout of A's style (C) or of B's (D). From the first touches, which of the two old lessons does each cue call back?"""
import sys;sys.path.insert(0,'.')
from method import *
from multiprocessing import Pool
import pandas as pd
EV=np.zeros((M,M));EV[np.arange(M),np.arange(M)]=.5
for a in SIDE:EV[np.arange(M),a]+=.125
STEPS=(0,1,2,4,8);POW=[np.linalg.matrix_power(EV,t) for t in STEPS]
def ring(at,z):
    """The touches spread through an even sheet. How steep is it along and across, as it spreads?"""
    u=np.zeros(M);u[at]=z;o=[]
    for p in POW:
        w=p@u;o+=[np.log(np.mean((w[A[:M]]-w[B[:M]])**2)+1e-9),np.log(np.mean((w[A[M:]]-w[B[M:]])**2)+1e-9)]
    return np.array(o+[np.log(np.mean(u*u)+1e-9)])
def look(v,m):t=np.clip(v[A]*v[B],-3,3);return np.array([t[:M][m[:M]].mean() if m[:M].any() else 0,t[M:][m[M:]].mean() if m[M:].any() else 0])
def links_of(L,f):l=np.clip(L.says(f),-.97,.97);return matrix(conduct(l),np.sign(l))
def settle_cost(S,at,z):
    """strain left after settling, and the full evidence (strain plus how much the sheet would have allowed)"""
    C=np.linalg.inv(S)[np.ix_(at,at)]+NOISE**2*np.eye(len(at));s=z@np.linalg.solve(C,z);return s,s+np.linalg.slogdet(C)[1]
def gauss(x,a,b,W):
    """x nearer to a than b, in units of usual variation"""
    return .5*((x-b)@W@(x-b)-(x-a)@W@(x-a))
def f(a):
    seed,last=a;P=[np.zeros(LN),np.zeros(LN)];Q=[np.ones(LN),np.ones(LN)];law=Law(1.);laws=[];sig={k:[] for k in('ring32','ring128','look32','look128')};usual=[];out=[];cum={}
    for k in range(86):
        sty='A' if k<40 else 'B' if k<80 else last;st='A' if sty=='C' else 'B' if sty=='D' else sty;num=(k%40)//10 if k<80 else 100
        R=layout(seed,st,num);y,at,z=problem((R,np.ones(M),np.random.default_rng([seed,k,7])));v=np.full(M,np.nan);v[at[:128]]=z[:128];m=~np.isnan(v[A]+v[B]);v=np.nan_to_num(v);v2=np.full(M,np.nan);v2[at[:32]]=z[:32];m2=~np.isnan(v2[A]+v2[B]);v2=np.nan_to_num(v2)
        x=features(*[np.clip(P[i]/np.maximum(Q[i],.05),-1,1) for i in(0,1)]);t=np.clip(v[A]*v[B],-3,3);s=dict(ring32=ring(at[:32],z[:32]),ring128=ring(at[:128],z[:128]),look32=look(v2,m2),look128=look(v,m))
        if k==40:laws.append(law);law=Law(1.)
        if k==80:laws.append(law)
        if k<80:
            for c in s:sig[c].append(s[c])
            law.learn(x,t,m)
        else:
            r={}
            for c in s:
                X=np.array(sig[c]);a_,b_=X[:40].mean(0),X[40:].mean(0);res=np.r_[X[:40]-a_,X[40:]-b_];W=np.linalg.inv(np.cov(res.T)+.02*np.eye(X.shape[1])*np.trace(np.cov(res.T))/X.shape[1]);r[c]=gauss(s[c],a_,b_,W)
            for n in(32,128):
                SA,SB=[settle_cost(links_of(L,x),at[:n],z[:n]) for L in laws];r[f'settle{n}']=.5*(SB[1]-SA[1]);r[f'strain{n}']=SB[0]-SA[0]
                F0=features(np.zeros(LN),np.zeros(LN));SA,SB=[settle_cost(links_of(L,F0),at[:n],z[:n]) for L in laws];r[f'settle_blank{n}']=.5*(SB[1]-SA[1])
            for c,w in r.items():
                cum[c]=cum.get(c,0)+w;out.append(dict(seed=seed,last=last,k=k-79,cue=c,right=(cum[c]>0)==(last=='C'),llr=cum[c]*(1 if last=='C' else -1)))
        for i,q in enumerate((.3,.06)):P[i]+=q*m*(v[A]*v[B]-P[i]);Q[i]+=q*m*((v[A]**2+v[B]**2)/2-NOISE**2-Q[i])
    return out
if __name__=='__main__':
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,l) for s in range(1601,1633) for l in 'CD']),[]))
    print('right lesson called back, by number of problems seen since the change');print(d.groupby(['cue','last','k'],sort=False).right.mean().unstack(['last','k']).round(2).to_string());print(d.groupby(['cue','k'],sort=False).right.mean().unstack().round(2).to_string())
