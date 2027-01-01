import pandas as pd,sys
d=pd.read_csv(sys.argv[1]);O=list(d.arm.unique())
for c in('score','noise','hard','quiet','mood'):print('\n',c);print(d.groupby(['room','life','arm'])[c].mean().unstack()[O].round(2).to_string())
