"""E321, stage 2. The same question in a sheet, with no rule for blame.

256 places on a 16 x 16 torus. Each place is where one thing happens, again and again, at that thing's own interval.
A place keeps time by a trace that is set to 1 by a touch and fades, dx/dt = -rho x. It gets ready when x falls to theta.
So rho is its clock and is part of the medium. Readiness too early or too late gives a surprise, in log time.
  theta   fast and private: this place's own thing
  m[k]    fields that gather surprise arriving from places around. Surprise spreads and fades, (1 - width^2 Laplacian) s = e
  rho     slow: takes over whatever stays in the narrow field
Nothing says what a fault is. A narrow field and a wide one both try to account for the same surprise.
"""
import sys,time,numpy as np,pandas as pd
from multiprocessing import Pool
N=16;NN=N*N;SIZE=.4;NOISE=.04;BEFORE=6000;AFTER=12000
_y,_x=np.divmod(np.arange(NN),N);BLOCK=(_y//4)*4+_x//4
def spread(width):
    """How far surprise from one place reaches, as the settled solution of spreading and fading. Peak 1."""
    k=2*np.pi*np.fft.fftfreq(N);lap=4-2*np.cos(k)[:,None]-2*np.cos(k)[None];g=np.fft.ifft2(1/(1+width**2*lap)).real;g/=g[0,0]
    return g[(_y[:,None]-_y[None])%N,(_x[:,None]-_x[None])%N]
ARMS={'whole':{},'no_wide':dict(g2=0.),'no_narrow':dict(g1=0.),'no_deep':dict(kappa=0.),'separate':dict(g1=0.,g2=0.,kappa=0.,firm=.3),'same_width':dict(w2=2.),'own_past':dict(past=True)}
CH=[('nothing',0),('world',0),('thing',0),('drift',1),('drift',4),('drift',8),('drift',12),('drift',16)]
def live(seed,change,blocks,arm,g1=.25,g2=.15,w1=2.,w2=40.,firm=.05,kappa=.0005,past=False,shape='block',log=None):
    r=np.random.default_rng([seed,322]);T=np.log(20)+r.normal(0,.5,NN);rho0=r.normal(0,.3,NN)-np.log(20);d=r.choice([-1,1])*SIZE   # log of the clock
    if shape=='block':hit=np.isin(BLOCK,r.permutation(16)[:blocks])
    else:hit=np.isin(np.arange(NN),r.permutation(NN)[:blocks*16])                       # the same number of places, scattered
    at=r.integers(NN,size=BEFORE+AFTER);noise=r.normal(0,NOISE,BEFORE+AFTER);pace=np.repeat(r.choice([-.15,0,.15],(BEFORE+AFTER)//400+1),400)
    K1,K2=spread(w1),spread(w2);drift=np.zeros(NN);knob=np.zeros(NN);th=np.zeros(NN);m1=np.zeros(NN);m2=np.zeros(NN);cnt=np.zeros(NN);unmet=np.ones(NN,bool);first=[];err=[];other=0;tr=[]
    for t in range(BEFORE+AFTER):
        if t==BEFORE:
            start=knob.copy();unmet[:]=True
            if change=='drift':drift=d*hit
            if change=='world':T=T+d
            if change=='thing':T=T.copy();T[r.choice(NN,8,replace=False)]+=d
        i=at[t]
        real=T[i]+pace[t]+noise[t]                                                       # log of the time between two touches
        ready=-(rho0[i]+drift[i]+knob[i])+th[i]+m1[i]+m2[i]                               # log of when the trace reaches threshold
        e=real-ready;cnt[i]+=1;th[i]+=max(firm,1/cnt[i])*e;m1+=g1*K1[i]*e;m2+=g2*K2[i]*e
        if kappa:
            z=kappa*m1*(m1*(m1+m2)>.0025) if past else kappa*m1                            # own_past: only where things really are off here
            knob-=z;m1-=z
        if t>=BEFORE:
            err.append(abs(e))
            if unmet[i]:
                if t-BEFORE>=100 and (change!='drift' or hit[i]):first.append(abs(e))
                unmet[i]=False
            if log is not None and (t-BEFORE)%log==0:tr.append((knob-start+drift).copy())
    res=np.abs(knob-start+drift)/SIZE;o=dict(seed=seed,change=change,blocks=blocks,arm=arm,shape=shape,hit=res[hit].mean() if change=='drift' else np.nan,healthy=res[~hit].mean() if not(change=='drift' and blocks==16) else np.nan,first=np.mean(first) if first else np.nan,early=np.mean(err[:600]),late=np.mean(err[-4000:]))
    return (o,np.array(tr),hit) if log is not None else o
def f(a):s,c,b,arm,sh=a;return live(s,c,b,arm,shape=sh,**ARMS[arm])
if __name__=='__main__':
    t=time.time()
    with Pool(int(sys.argv[4]) if len(sys.argv)>4 else 4) as p:d=pd.DataFrame(p.map(f,[(s,c,b,a,sh) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for c,b in CH for a in ARMS for sh in(('block','scattered') if c=='drift' and b in(4,8) else ('block',))],chunksize=4))
    d.to_csv(sys.argv[1],index=False);print('seconds',round(time.time()-t))
