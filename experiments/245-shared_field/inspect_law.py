from model import *
def check(seed):
    d=dict(np.load(f'world{seed}.npz'));a,b,x,y,basis=oscillator(seed)
    V=pretrain(d,'field')
    # Exact law only used for diagnostics.
    E=np.eye(4).reshape(4,2,2)
    truth=(E[None,:,:,:]@E[:,None,:,:]).reshape(16,4)
    rng=np.random.default_rng(253000+seed)
    Q=np.linalg.qr(rng.normal(size=(4,4)))[0]
    def mix(x):return (x.reshape(-1,4)@Q).reshape(x.shape)
    v=combine(V,mix(a),mix(b))
    decoded=(v.reshape(-1,4)@Q.T).reshape(a.shape)
    out=[]
    for key,M in [('aligned',combine(V,a,b)),('scrambled',decoded)]:
        out.append([seed,key,err(action(M,x)@basis,y@basis),err(V,np.broadcast_to(truth,V.shape)),err(V.mean(0),truth),((np.abs(V)>.5)==(truth!=0)).mean()])
    return out
if __name__=='__main__':save(check,'diagnostic','seed mode error law meanlaw support')
