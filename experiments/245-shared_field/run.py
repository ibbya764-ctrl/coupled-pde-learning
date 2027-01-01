from model import *
def bench(seed):
    d=dict(np.load(f'world{seed}.npz'));a,b,x,y,basis=oscillator(seed)
    rows=[]
    def score(mode,p):
        rows.append([seed,mode,err(p@basis,y@basis)])
    score('persistence',x)
    score('explicit',action(b,action(a,x)))
    score('wrong_order',action(a,action(b,x)))
    for mode in ['field','pooled','local','shuffled','fixed','swapped']:
        V=pretrain(d,mode)
        if seed==1:np.save(f'{mode}.npy',V)
        score(mode,action(combine(V,a,b),x))
        if mode=='field':
            score('reversed',action(combine(V,b,a),x))
            # A common random coordinate change not seen during pretraining
            Q=np.array([[1.,.47],[.16,-.8]])
            score('relabel',action(np.linalg.inv(Q),action(combine(V,Q@a@np.linalg.inv(Q),Q@b@np.linalg.inv(Q)),action(Q,x))))
    return rows
if __name__=='__main__':save(bench,'out','seed mode error')
