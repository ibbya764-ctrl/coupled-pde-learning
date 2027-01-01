from learner import *
def generate(seed):
    r=np.random.default_rng(245000+seed);m=np.load(f'model{seed}.npz')
    def points(shape,scale):
        a=r.uniform(-np.pi,np.pi,shape)
        return scale*np.stack([np.cos(a),np.sin(a)],-1)
    def encode(x):
        out=[]
        for f in np.array_split(x.reshape(-1,16,2),max(1,x.size//4096)):
            X,Y,*_=sample(r,1+f[...,0],f[...,1],.006)
            out.append(infer(X,Y,m['w'],m['B'],8).mean(2))
        return np.concatenate(out).reshape(x.shape)
    origin=encode(np.zeros((128,2))).mean(0)
    stripe=(np.arange(256)//16-seed)%16
    block=(np.arange(256)//64)*4+(np.arange(256)%16)//4
    ang=r.uniform(-np.pi,np.pi,16)
    c,s=np.cos(ang),np.sin(ang)
    Q=(np.stack([c,-s,s,c],-1).reshape(16,2,2)@np.array([[1,.42],[0,.9]]))[block]
    def rotation(shape):
        c,s=points(shape,1).transpose(2,0,1)
        return np.stack([c,-s,s,c],-1).reshape(*shape,2,2)
    A=rotation((20,256))
    A[8:16,:,:,1]*=-1
    # Interleave eight rotations and eight reflections, then four unseen deformations.
    A[:16]=A[:16].reshape(2,8,256,2,2).transpose(1,0,2,3,4).reshape(16,256,2,2)
    B=np.broadcast_to(np.eye(2),(4,256,2,2)).copy()
    B[...,0,1]=r.uniform(-.55,.55,(4,256))
    B[...,1,1]=r.uniform(.72,1.18,(4,256))
    A[16:]=A[16:]@B
    # Geometry channel: estimate each transformation from eight moving points.
    p=points((8,20,256),1);q=action(A,p)+r.normal(0,.012,p.shape)
    G=np.zeros_like(A)
    for _ in range(48):G+=.95*((q-action(G,p))[...,None]*p[...,None,:]).mean(0)
    # Wave channel sees unrelated vectors acted on by a hidden conjugate.
    T=Q@A@np.linalg.inv(Q)
    x=points((20,256),.12);y=action(T,x)
    a=points((4,4,256),.12);b=action(T[16:],a)
    z=encode(np.concatenate([x,y,a.reshape(-1,256,2),b.reshape(-1,256,2)]))-origin
    np.savez(f'pair{seed}.npz',G=G,X=z[:20],Y=z[20:40],U=z[40:56].reshape(a.shape),V=z[56:].reshape(b.shape),origin=origin,y=y[16:],stripe=stripe,block=block)
if __name__=='__main__':
    with Pool(3) as pool:pool.map(generate,range(1,17),chunksize=1)
