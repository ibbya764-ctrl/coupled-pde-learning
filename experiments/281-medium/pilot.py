from medium import *
def trial(s):
    train,test,_,_=setup(s,True)
    pair,x=train(3000);u,y=test(8)
    for k,l,b in [(4,0,.5),(8,0,.5),(8,.04,.5),(8,.02,.75),(8,.06,1),(16,.02,.75),(16,.04,.5),(4,.02,.75)]:
        W=fit(pair,x,k,s,'on',l,b)
        print(s,k,l,b,measure(W,u,y)[[0,1,4,8]].round(1),np.linalg.svd(W[0],compute_uv=False)[:6].round(2),flush=True)
if __name__=='__main__':
    with Pool(2) as pool:pool.map(trial,[1,2])
