import pandas as pd
s=pd.read_csv('growth.csv')
print(s.query('method=="gain"').groupby('case').agg({'value':['mean',lambda x: (x>.1).sum()],'size':'mean'}))
print(s.pivot_table(index='case',columns='method',values='value').round(4))
