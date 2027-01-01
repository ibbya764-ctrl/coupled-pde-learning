import pandas as pd, numpy as np
d=pd.read_csv('holes.csv')
truth={'ring':(1,1),'two_cycles':(1,2),'sphere':(1,0),'separate':(2,2)}
d['ok']=[(c,l)==truth[k] for k,c,l in zip(d.case,d.components,d.loops)]
print(d.pivot_table(index=['case','noise'],columns='scale',values='ok').round(3).to_string())
