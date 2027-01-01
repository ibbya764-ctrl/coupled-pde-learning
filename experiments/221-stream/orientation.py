from learner import *
def measure(seed):
 d=np.load(f'mixed{seed}.npz');z=d['z'][N:]
 A=np.linalg.det(d['A'][N:])
 sel=A.prod(1)<0
 R=d['region'];core=(np.arange(256)//16-seed)%8
 inner=(core>=2)&(core<=5)
 x,y=z[:-1][sel],z[1:][sel]
 pred=np.linalg.det(relation(x,y))
 hit=pred*A[sel][:,R]>0
 return [seed,len(x),hit.mean(),hit[:,inner].mean(),hit[:,~inner].mean()]
if __name__=='__main__':
 with Pool(3) as p:rows=p.map(measure,range(1,17))
 np.savetxt('orientation.csv',rows,delimiter=',',header='seed,steps,all,interior,outer',comments='')
 print(np.sum(rows,0)[1],np.mean(rows,0)[2:])
