from network import run
from factor import run_field
from fresh_world import save,err,np
import time
def trial(seed):
    for _ in range(360):
        try:
            with np.load(f'cache{seed}.npz') as c:F,now=c['F'],c['now']
            break
        except (OSError,ValueError):time.sleep(1)
    d=np.load(f'mixed{seed}.npz');z=d['z']
    P=run(z,F,now,seed)
    assert np.allclose(P['base'],run_field(z,F,now,16,0,False,seed,False,'smooth')[0])
    P['wide']=run_field(z,F,now,40,0,False,seed,False,'smooth')[0]
    for w in ['history','permuted']:
        P[w+'_write']=run(z,F,now,seed,write=w,modes=['base'])['base']
    if seed==1:
        small=run(z[:62],F[:60],now[:60],seed)
        for name,p in small.items():assert np.allclose(p,P[name][:61])
    age=d['age'][:,d['region']];ids=d['ids'][:,d['region']]
    keep=(age==1)&(d['visit'][:,d['region']]>1)
    np.savez(f'pred{seed}.npz',**P)
    rows=[]
    for name,p in P.items():
        def score(mask):return err(p[mask],z[1:][mask])
        rows.append([seed,name,keep.sum()//128,score(keep),score((age==1)&(ids>=6)),score(slice(1,None)),err(p[keep],P['base'][keep])])
    np.savetxt(f'partial{seed}.csv',np.array(rows,str),fmt='%s',delimiter=',')
    return rows
if __name__=='__main__':save(trial,'evaluation','seed name returns repeat novel overall displacement')
