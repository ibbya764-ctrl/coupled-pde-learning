from learn import *
def test(seed):
    r=np.random.default_rng(940000+seed)
    m=np.load('model%d.npz'%seed);w,B=m['w'],m['B']
    def get(t):
        x,y,*_=sample(r,1+.33*np.cos(t),.23*np.sin(t))
        return infer(x,y,w,B,8).mean(2).reshape(-1,2)
    def aug(z):return np.column_stack([z,np.ones(len(z))])
    angle=np.pi/4
    t=r.uniform(-np.pi,np.pi,(16,16))
    z=get(t);f=get(t+angle)
    A=np.linalg.lstsq(aug(z),f,rcond=None)[0]
    delta=f-z
    t=r.uniform(-np.pi,np.pi,(16,16))
    start=get(t);pred=start.copy();rows=[]
    for h in range(1,9):
        pred=aug(pred)@A
        if h in [1,2,4,8]:
            target=get(t+h*angle)
            for k,y in [('affine',pred),('unchanged',start),('offset',start+h*delta.mean(0))]:
                rows.append([seed,h,k,np.linalg.norm(y-target)/np.linalg.norm(target-target.mean(0))])
    return rows
if __name__=='__main__':
    with Pool(3) as pool:out=pool.map(test,range(1,17))
    with open('composition.csv','w') as f:
        writer=csv.writer(f);writer.writerow('seed h method error'.split())
        for rows in out:writer.writerows(rows)
