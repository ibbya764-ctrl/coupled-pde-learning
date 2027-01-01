from diagnostic import *
def inspect_one(seed):
 d=np.load(f'mixed{seed}.npz');c=np.load(f'cache{seed}.npz')
 p,log=run(d['z'],c['F'],c['now'],seed,modes=['history'])
 if __import__('os').path.exists(f'pred{seed}.npz'):
    assert np.allclose(p['history'],np.load(f'pred{seed}.npz')['history'])
 return [[seed,*row] for row in log]
if __name__=='__main__':
 with Pool(2) as pool:rows=pool.map(inspect_one,range(1,17))
 np.savetxt('traces.csv',np.vstack(rows),delimiter=',',header='seed,tick,positive,above_001,weighted_distance,all_distance',comments='')
 print(np.asarray(rows)[:,-1].mean(0))
