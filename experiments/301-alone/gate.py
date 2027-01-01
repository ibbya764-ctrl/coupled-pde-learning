"""Does forgetting come from learning on sub-threshold jitter? python gate.py {0 original, 1 firing only} {dt}"""
import sys,medium
from run import *
gate=sys.argv[1]=='1';dt=float(sys.argv[2])
if gate:
    src=open('medium.py').read().replace("rise=np.maximum(new-v,0)[:,None]","rise=(np.maximum(new-v,0)*(new>.2))[:,None]")
    ns={};exec(compile(src,'gated','exec'),ns)
    import run;run.Sheet=ns['Sheet']
    for k in ('live',):globals()[k]=ns[k]
    globals()['Sheet']=ns['Sheet']
seeds=list(range(1501,1507));B=6
paths=np.array([route(np.random.default_rng([s,1]),L) for s in seeds])
s=Sheet(naive(B),dt=dt);live(s,paths);ev=s.take();F=flow(ev,B);C0=s.C
import run
q,_,_=run.alone(np.concatenate([C0,C0]),seeds*2,3000.,dt=dt,tag=30,learn=True,eta=np.repeat([1.,.03],B)[:,None,None,None])
_,e,_=run.alone(q.C,seeds*2,1000.,dt=dt,tag=10)
for j,r in enumerate((1.,.03)):
    print('firing-only learning' if gate else 'original','dt',dt,'rate',r,'kept',np.mean([cosine(q.C[j*B+b]-U,C0[b]-U) for b in range(B)]).round(3),'strength kept',np.mean([np.linalg.norm(q.C[j*B+b]-U)/np.linalg.norm(C0[b]-U) for b in range(B)]).round(3),'longest',np.mean([passes(e,j*B+b,paths[b])[0] for b in range(B)]).round(1))
