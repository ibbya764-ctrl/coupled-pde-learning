"""Pilot only. Fit the best law by regression on many layouts of one style, then use it on C's. How much is there to gain?"""
import sys;sys.path.insert(0,'.')
import method;from method import *
from multiprocessing import Pool
import pandas as pd
def run(seed,style,stretch,W=None,n=20,quick=.3,slow=.06,before='B'):
    """One layout after another of another style. Returns features and outcomes, or errors when W is given."""
    method.STRETCH['C']=stretch if style in 'AC' else (1/stretch if style=='B' else 1.);R=layout(seed,'C');method.STRETCH['O']=1/stretch if before=='B' else 1.;R0=layout(seed+9000,'O')
    P=[np.zeros(LN),np.zeros(LN)];Q=[np.ones(LN),np.ones(LN)];X=[];T=[];e=[]
    for k in range(-40,n):
        w=(R0 if k<0 else R,np.ones(M),np.random.default_rng([seed,k+99,7]));y,at,z=problem(w);v=np.empty(M);v[at]=z
        if k>=0:
            f=features(*[np.clip(P[i]/np.maximum(Q[i],.05),-1,1) for i in(0,1)]);X.append(f);T.append(np.clip(v[A]*v[B],-3,3))
            if W is not None:
                l=f[:,2] if W=='links' else np.concatenate([f[:M]@W[0],f[M:]@W[1]]);l=np.clip(l,-.97,.97);e.append(np.sqrt(np.mean((settle(matrix(conduct(l),np.sign(l)),at[:32],z[:32])-y)**2)))
        for i,q in enumerate((quick,slow)):P[i]+=q*(v[A]*v[B]-P[i]);Q[i]+=q*((v[A]**2+v[B]**2)/2-NOISE**2-Q[i])
    return np.array(X),np.array(T),e
def job(a):
    st,lab=a;out={}
    for sty in('A','B','O','links'):
        if sty=='links':W='links'
        else:
            D=[run(s,sty,st) for s in range(5000,5030)];W=[]
            for o in(0,1):F=np.concatenate([x[:,o*M:(o+1)*M].reshape(-1,NF) for x,_,_ in D]);t=np.concatenate([y[:,o*M:(o+1)*M].ravel() for _,y,_ in D]);W.append(np.linalg.solve(F.T@F+10*np.eye(NF),F.T@t))
            if st==4:print(sty,np.round(W,2))
        e=np.array([run(s,'A',st,W)[2] for s in range(1601,1613)]).mean(0);out[sty]=[e[0],e[1:4].mean(),e[4:10].mean(),e[10:].mean()]
    return st,out
if __name__=='__main__':
    with Pool(4) as p:
        for st,o in p.map(job,[(2.5,0),(4,0),(8,0)]):print('\nstretch',st);print(pd.DataFrame(o,index=['1','2-4','5-10','11-20']).T.round(3))
