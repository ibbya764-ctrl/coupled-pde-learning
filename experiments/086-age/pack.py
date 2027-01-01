from growing import *
def pack(bank):
    n=bank.count
    lengths=(n>0).sum(axis=0).astype('<u2')
    valid=(np.arange(len(n))[:,None,None]<lengths)
    assert np.array_equal(valid,n>0)
    return lengths.tobytes()+bank.maps[valid].tobytes()+n[valid].tobytes()
def restore(data):
    sizes=np.frombuffer(data,'<u2',count=256).reshape(16,16)
    val=np.frombuffer(data,np.uint8,offset=512).reshape(2,-1)
    nz=(np.arange(sizes.max())[:,None,None]<sizes)
    bank=Growing('growing')
    bank.maps=np.zeros(nz.shape,np.uint8);bank.count=np.zeros_like(bank.maps)
    bank.maps[nz],bank.count[nz]=val
    # clock is unused in this model
    return bank
def runpack(seed):
    rows=[]
    for kind,ep,k,f,t in streams(seed,offset=455000,extra=True):
        if ep==0:bank=Growing('growing')
        d=reinforce(f)
        pred=bank.step(f,d)
        size=bank.payload()
        data=pack(bank)
        b=restore(data)
        assert np.array_equal(b.maps,bank.maps) and np.array_equal(b.count,bank.count)
        bank=b
        rows.append([seed,kind,ep,k,'packed',rel(roll(f,pred),t),len(data),len(bank.maps),size])
    return rows
if __name__=='__main__':
 with Pool(8) as pool:rows=sum(pool.map(runpack,range(24)),[])
 with open('packed.csv','w') as f:
    w=csv.writer(f);w.writerow('seed world episode kind model error bytes cells original'.split());w.writerows(rows)
 from report import *
 r=read('packed');base=read('confirm_age');old=base[base['model']=='growing']
 assert np.array_equal(old['error'],r['error'])
 for s in np.unique(r['world']):
    a=subset(r,s,'packed')
    print(s,a['bytes'].max()/1024,a['original'].max()/1024,a['bytes'].reshape(24,-1)[:,-1].mean()/1024)
