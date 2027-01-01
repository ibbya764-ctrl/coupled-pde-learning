"""One life of 'whole' (one law shared by all places) for the page to start from, and a short stretch to check the page's sums against. python window/export.py"""
import sys,json,numpy as np;sys.path.insert(0,'.')
import world
from medium import Sheet,EVEN,M
from run import ARMS
from watch import laws
d=world.life(1601);s=Sheet(seed=1601,**ARMS['whole']);s.live(d);r=lambda a,k=6:np.round(np.asarray(a),k).tolist()
# reading a law from outside: the line that best turns laws into amounts of each kind, over true laws fitted to noiseless movement
q=np.random.default_rng(0);C=q.uniform(-.8,.8,(400,4));X=[]
from medium import _ahead,D;from method import SIDE
W=[]
for c in C:
    b=Sheet(whole=True,shift=.03,floor=1e-3);v=world.GRAIN@q.normal(0,1,(M,2));w=np.zeros((1,20))
    for _ in range(4):                                                     # the law whose run best gives the move
        m=v.copy();F=np.empty((M,10));tr=np.zeros((M,2,D));_ahead(m,w,F,tr,SIDE,1e9);J=tr.reshape(-1,20);w=w+np.linalg.solve(J.T@J+1e-2*np.eye(20),J.T@(.97*world.move(v,c)-m).ravel())[None]
    W.append(w[0])
W=np.array(W);R=np.linalg.lstsq(np.c_[W,np.ones(400)],C,rcond=None)[0];print('reading laws, correlation',[round(np.corrcoef(np.c_[W,np.ones(400)]@R[:,i],C[:,i])[0,1],3) for i in range(4)])
o=dict(w=r(s.w[0]),V=r(s.V[0],9),mean=r(s.mean[0]),ways=r(s.ways[0],8),P=r(s.P.mean()),even=r(EVEN[0],7),read=r(R,4))
open('window/state.json','w').write(json.dumps(o,separators=(',',':')))
# the check: both sheets, from the same start
t=world.test(1601,'three',0,d['v'][-1]);c=Sheet(seed=1,**ARMS['whole']);c.w[:]=o['w'];c.V[:]=o['V'];c.mean[:]=o['mean'];c.ways[:]=o['ways'];c.P[:]=o['P'];c.m[:]=0;e=c.live(t,learn=False)
k=Sheet(seed=1,whole=True,**ARMS['quick']);k.P[:]=1;f=k.live(t,learn=False)
json.dump(dict(v=r(t['v'],9),at=t['at'].tolist(),z=r(t['z'],9),err=e.tolist(),quick=f.tolist(),m=c.m.tolist(),c=t['c'][0].tolist(),move=world.move(t['v'][0],[.3,-.4,.5,.2]).tolist()),open('/tmp/claude-0/s/144156983072/scratchpad/check.json','w'))
