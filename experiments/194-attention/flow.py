from learn import *
from scipy.ndimage import map_coordinates
def observe(r,m,t,warp,noise):
    s=t+warp*np.sin(t)
    c=1+.33*np.cos(s);d=.23*np.sin(s)
    x,y,*_=sample(r,c.reshape(-1,16),d.reshape(-1,16),noise)
    return infer(x,y,m['w'],m['B'],8).mean(2).reshape(-1,2)
def design(z):return np.column_stack([z,np.ones(len(z))])
class Transport:
    def __init__(self,z,f,n=12):
        self.A=np.linalg.lstsq(design(z),f,rcond=None)[0]
        self.g=np.zeros((65,65,3,5))
        a=design(z)
        np.add.at(self.g,tuple(self.pos(z).round().astype(int)),a[:,:,None]*np.column_stack([a,f])[:,None,:])
        for _ in range(n):
            self.g=.2*(self.g+sum(np.roll(self.g,j,axis=i) for i in [0,1] for j in [-1,1]))
    def pos(self,z):return np.clip(z.T/.02+32,0,64)
    def apply(self,z,mode):
        a=design(z)
        if mode=='affine':return a@self.A
        p=self.pos(z);g=np.stack([map_coordinates(v,p,order=1) for v in self.g.reshape(65,65,15).transpose(2,0,1)],-1).reshape(-1,3,5)
        if mode=='displace':return z+(g[:,2,3:]-g[:,2,:2])/(g[:,2,2:3]+1e-10)
        reg=np.diag([.00002,.00002,.0000001])
        M=np.linalg.solve(g[:,:,:3]+reg,g[:,:,3:]+reg@self.A)
        return (a[:,None,:]@M)[:,0]
def run(seed):
    r=np.random.default_rng(1730000+seed);m=np.load('model%d.npz'%seed)
    rows=[]
    for warp in [0,.65]:
        t=r.uniform(-np.pi,np.pi,768);step=np.pi/8
        a=observe(r,m,t,warp,.003);b=observe(r,m,t+step,warp,.003)
        fw=Transport(a,b);bw=Transport(b,a)
        t=r.uniform(-np.pi,np.pi,192)
        z=observe(r,m,t,warp,.003)
        targets={h:observe(r,m,t+step*h,warp,.003) for h in [1,4,8,16,-4,0]}
        def score(y,h):
            u=targets[h]
            return np.linalg.norm(y-u)/np.linalg.norm(u-u.mean(0))
        for mode in ['affine','displace','local']:
            v=z.copy();rev=z.copy()
            for h in range(1,17):
                v=fw.apply(v,mode)
                if h<=4:rev=bw.apply(rev,mode)
                if h in [1,4,8,16]:rows.append([seed,warp,mode,str(h),score(v,h)])
                if h==4:
                    back=v.copy()
                    for _ in range(4):back=bw.apply(back,mode)
                    rows.append([seed,warp,mode,'back',score(back,0)])
                    rows.append([seed,warp,mode,'-4',score(rev,-4)])
            rows.append([seed,warp,mode,'identity',score(z,16)])
        if seed==1 and warp:
            np.savez('example.npz',a=a,b=b,z=z)
    return rows
def save(fn,path,header):
    with Pool(3) as pool:out=pool.map(fn,range(1,17))
    with open(path+'.csv','w') as f:
        writer=csv.writer(f);writer.writerow(header.split())
        for rows in out:writer.writerows(rows)
if __name__=='__main__':save(run,'flow','seed warp mode steps error')
