"""Re-run a paired E297 condition and check archived aggregates without writes."""
from pathlib import Path
import os,sys,csv
root=Path(__file__).resolve().parent
os.environ['OPENBLAS_NUM_THREADS']='1'
os.chdir(root/'experiments/297-online')
sys.path.insert(0,os.getcwd())
import numpy as np
from online import run
from report import measurements
for mode,lr,current,fresh in [('frozen',0,80.043,45.703),('live',.05,69.448,37.278)]:
    a,b,_=measurements(1,1,mode)
    np.testing.assert_allclose([a[:,8:].mean(),b[:,-1].mean()],[current,fresh],atol=.001)
    rows,snapshot=run(1301,1,mode,lr,1)
    np.testing.assert_allclose([v[6] for v in rows],a[0],rtol=1e-5)
    np.testing.assert_allclose(snapshot[5:],b[0],rtol=1e-5)
    print(mode,'passed',current,fresh)
with open('diversity.csv') as f:
    resets=list(csv.DictReader(f))
assert len(resets)==72 and all(float(row['norm256'])==0 for row in resets)
print('All 72 reset controls ended at zero.')
