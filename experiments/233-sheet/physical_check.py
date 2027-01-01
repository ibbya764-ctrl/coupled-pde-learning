from world import *
def test(seed):
    d=np.load(f'mixed{seed}.npz');m=np.load(f'model{seed}.npz')
    S,a,b,U,V=generate(seed,True);assert np.array_equal(S,d['S'])
    keep=(d['visit'][:,d['region']]>1)&(d['age'][:,d['region']]==1)
    ix=np.where(keep.any(1))[0]
    mask=keep[ix].reshape(-1,16)
    def select(a):return a.reshape(len(S),16,16,16)[ix].reshape(-1,16,16)
    def advance(u,v,z):
        W=m['w']+((z[ix]+d['origin']).reshape(-1,16,2)[:,:,None,:]@m['B'])
        h=u+dt*.5*predict_rate(u,v,W);k=v+dt*.5*predict_rate(v,u,W)
        return u+dt*predict_rate(h,k,W),v+dt*predict_rate(k,h,W)
    u,v=advance(select(a),select(b),d['z'])
    target=np.stack([q[ix+1].reshape(-1,16,16) for q in (U,V)])
    data={k:v for prefix in ['sheet','control','extra'] for k,v in np.load(f'{prefix}{seed}.npz').items()}
    rows=[]
    for name in ['independent','ring','shuffle','aligned','gated','stride12','fifo16','reservoir','both','aligned_shuffle']:
        p=data[name]
        val=np.stack(advance(*advance(u,v,p),p))
        rows.append([seed,name,err(val[:,mask],target[:,mask])])
    return rows
if __name__=='__main__':save(test,'new_physical','seed mode wave')
