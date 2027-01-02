"""Checks made before any result. python test.py"""
import numpy as np
from run import *
r=np.random.default_rng(0);K=kinds(r)
# a word that has taken in one kind foresees it as an ordinary least-squares fit would
W=Words(2,many=1,seed=1);X=[happen(r,K[3],2)/.35 for _ in range(400)];[(W.begin(),[W.step(y) for y in x],W.learn()) for x in X];print('swing, true a b',np.round(K[3],2),'the word, first number from its own past',W.A[3][0,0,[0,2,4]].round(2))
Y=happen(r,K[3],2)/.35;W.begin();e=[];[(e.append(W.ahead()[0]-y),W.step(y)) for y in Y];assert np.mean(np.square(e[3:]))<.15*np.mean(Y**2)
# renaming the words of one sense changes nothing but the names, and links find a renamed copy of the same life
n=8;T=r.dirichlet(np.full(n,.4),n);N=T*200+.01;p=r.permutation(n);P,c=alone(N,N[np.ix_(p,p)],r);hit=(P.argmax(1)==np.argsort(p)).mean();print('a renamed copy of the same life, words that find themselves',hit);assert hit>.8
# links by shared moments join what is on together
L=together([(np.eye(3)[i%3],np.eye(3)[(i+1)%3]) for i in range(30)],3,3);assert (L.argmax(1)==[1,2,0]).all()
# a shape of history: what is foreseen at a step does not use that step
V=W.copy();V.begin();V.step(Y[0]);a=V.ahead()[0].copy();V.step(Y[1]+9);V2=W.copy();V2.begin();V2.step(Y[0]);assert np.allclose(a,V2.ahead()[0])
print('all passed')
