"""Two ways for the words of two senses to find each other."""
import numpy as np
def together(pairs,KA,KB,start=.02):
    """shared moments: words that are on at the same time become linked"""
    L=np.full((KA,KB),start)
    for a,b in pairs:L+=np.outer(a,b)
    return L
def even(P,a,b,n=30):
    for _ in range(n):P*=(a/P.sum(1))[:,None];P*=b/P.sum(0)
    return P
def alone(NA,NB,r,guesses=40,steps=60):
    """no shared moment at all. NA, NB: how often one word followed another, in each sense. Links that agree with the links around them, along what follows what, grow. Several guesses
    start from chance, and the one that agrees best is kept (E334). Returns links, and how much better the best agrees than the usual guess"""
    JA=NA/NA.sum();JB=NB/NB.sum();a=(JA.sum(0)+JA.sum(1))/2;b=(JB.sum(0)+JB.sum(1))/2;XA=np.log((JA+1e-4)/(np.outer(a,a)+1e-4));XB=np.log((JB+1e-4)/(np.outer(b,b)+1e-4));best=[];A2,B2=XA**2,XB**2;u=np.outer(a,b)
    for g in range(guesses):
        P=even(u*np.exp(r.normal(0,1,u.shape)),a,b)
        for i in range(steps):
            C=(A2@a)[:,None]+(B2@b)[None]-2*XA@P@XB.T+(A2.T@a)[:,None]+(B2.T@b)[None]-2*XA.T@P@XB;t=.3+2.*i/steps;P=even(u*np.exp(-t*(C-C.min()))+1e-9,a,b)
        C=(A2@a)[:,None]+(B2@b)[None]-2*XA@P@XB.T;best.append(((C*P).sum(),g,P))
    best.sort(key=lambda x:x[0]);c=np.array([x[0] for x in best]);return best[0][2],c
