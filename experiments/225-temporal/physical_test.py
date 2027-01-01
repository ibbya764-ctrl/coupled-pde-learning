from world import *
def test(seed):
    d=np.load(f'mixed{seed}.npz');m=np.load(f'model{seed}.npz')
    S,a,b,U,V=generate(seed,True);assert np.array_equal(S,d['S'])
    ix=np.arange(16,len(S)-1,8)
    def select(a):return a.reshape(len(S),16,16,16)[ix].reshape(-1,16,16)
    def advance(u,v,z):
        W=m['w']+((z[ix]+d['origin']).reshape(-1,16,2)[:,:,None,:]@m['B'])
        h=u+dt*.5*predict_rate(u,v,W);k=v+dt*.5*predict_rate(v,u,W)
        return u+dt*predict_rate(h,k,W),v+dt*predict_rate(k,h,W)
    u,v=advance(select(a),select(b),d['z'])
    target=np.stack([q[ix+1].reshape(-1,16,16) for q in (U,V)])
    P=np.load(f'prediction{seed}.npz')['P']
    R=np.load(f'response{seed}.npz')['P']
    rows=[]
    for name,p in zip(['rate1','competitive','previous','replace','bank_blend','fast_blend','half_blend','persistence','future_sensor'],[*P,*R,.5*(P[0]+P[2]),d['z'][:-1],d['z'][1:]]):
        val=advance(*advance(u,v,p),p)
        rows.append([seed,name,err(np.stack(val),target)])
    return rows
if __name__=='__main__':save(test,'physical_scores','seed mode wave')
