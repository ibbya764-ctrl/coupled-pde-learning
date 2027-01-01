"""Pilot only. With T touches per problem, what does each style's law do for an A-like layout, and can prediction error alone tell the laws apart?"""
import sys;sys.path.insert(0,'.')
import method;from method import *
from multiprocessing import Pool
import pandas as pd
def run(seed,style,T,W=None,n=12,quick=.3,slow=.06):
    R=[layout(seed,style,1),layout(seed,'O',2)];P=[np.zeros(LN),np.zeros(LN)];Q=[np.ones(LN),np.ones(LN)];X=[];Y=[];K=[];e=[]
    for k in range(-30,n):
        w=(R[1] if k<0 else R[0],np.ones(M),np.random.default_rng([seed,k+99,7]));y,at,z=problem(w);v=np.full(M,np.nan);v[at[:T]]=z[:T];both=~np.isnan(v[A]+v[B]);v=np.nan_to_num(v)
        if k>=0:
            f=features(*[np.clip(P[i]/np.maximum(Q[i],.05),-1,1) for i in(0,1)]);X.append(f);Y.append(np.clip(v[A]*v[B],-3,3));K.append(both)
            if W is not None:
                l=np.clip(f[:,2] if W=='links' else np.concatenate([f[:M]@W[0],f[M:]@W[1]]),-.97,.97);e.append(np.sqrt(np.mean((settle(matrix(conduct(l),np.sign(l)),at[:32],z[:32])-y)**2)))
        for i,q in enumerate((quick,slow)):P[i]+=q*both*(v[A]*v[B]-P[i]);Q[i]+=q*both*((v[A]**2+v[B]**2)/2-NOISE**2-Q[i])
    return np.array(X),np.array(Y),np.array(K),e
def job(T):
    out={};sq={}
    for sty in('A','B','O','links'):
        W='links'
        if sty!='links':
            D=[run(s,sty,T) for s in range(5000,5040)];W=[]
            for o in(0,1):c=slice(o*M,(o+1)*M);F=np.concatenate([x[:,c][m[:,c]] for x,_,m,_ in D]);t=np.concatenate([y[:,c][m[:,c]] for _,y,m,_ in D]);W.append(np.linalg.solve(F.T@F+10*np.eye(NF),F.T@t))
        r=[run(s,'A',T,W) for s in range(1601,1617)];e=np.array([x[3] for x in r]).mean(0);out[sty]=[e[0],e[1:4].mean(),e[4:8].mean(),e[8:].mean()]
        if sty!='links':sq[sty]=np.array([[(((np.concatenate([x[k,:M]@W[0],x[k,M:]@W[1]])-y[k])**2)[m[k]]).mean() for k in range(12)] for x,y,m,_ in r])
    d=sq['B']-sq['A'];o=sq['O']-sq['A'];return T,pd.DataFrame(out,index=['1','2-4','5-8','9-12']).T.round(3),f'error of B law minus A law per problem: {d.mean():.4f}, sd {d.std():.4f}; over 12 problems A law wins in {(d.mean(1)>0).mean():.0%}. O minus A {o.mean():.4f}, sd {o.std():.4f}, A wins {(o.mean(1)>0).mean():.0%}'
if __name__=='__main__':
    with Pool(4) as p:
        for T,o,t in p.map(job,(64,128,192,256)):print('\ntouches',T);print(o);print(t)
