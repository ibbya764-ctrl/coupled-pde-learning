from dimension import *
def extra(seed,layout='bands'):
    rows=run(seed,layout)
    label,(x,y,_,_),(X,Y,Z,W)=world(seed,layout)
    S=x.transpose(0,2,1)@x/x.shape[1];R=x.transpose(0,2,1)@y/y.shape[1]
    I=np.broadcast_to(np.eye(16),S.shape)
    for mode in ['average','reduced','pca_oracle','shuffled']:
        if mode=='average':
            A=np.broadcast_to(np.linalg.solve(S.mean(0)+.15*np.eye(16),R.mean(0)),I.shape);B=I
        elif mode=='reduced':
            # Singular-value shrinkage of local cross covariance
            U,s,V=np.linalg.svd(R)
            A=(U*np.maximum(s[:,None]-.45,0))@V;B=I
        elif mode=='pca_oracle':
            A=np.linalg.eigh(S)[1];A=A*(np.arange(16)[None,:]>=16-np.array(target)[label,None])[:,None,:]
            B=A.transpose(0,2,1)@np.linalg.solve(S+.15*np.eye(16),R)
        elif mode=='shuffled':
            A,B=train(x,np.roll(y,1,axis=1),'field',seed)
        rows+=score(label,X,Y,Z,W,A,B,mode,seed)
    return rows
def stress(seed):return extra(seed,'random')
if __name__=='__main__':
    with Pool(3) as pool:
        save_rows(pool.map(extra,range(1,17)),'scores.csv')
        save_rows(pool.map(stress,range(17,33)),'stress.csv')
