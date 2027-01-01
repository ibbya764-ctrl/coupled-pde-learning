from stats import *
d=sum([load(f) for f in ['consolidated','sheet','control','extra','factor']],[])
for a,b in [('independent','smooth'),('reservoir','smooth'),('smooth','growing'),('sparse','smooth'),('independent','aligned'),('sharp','aligned'),('smooth','aligned'),('aligned','gated'),('aligned','both'),('shuffle','ring'),('aligned_shuffle','both'),('independent','ring'),('fifo16','gated'),('reservoir','gated'),('sparse','gated'),('gated','growing')]:
 diff(d,a,b,'repeat',1)
for c,k in [('all',-1),('novel',1),('long',1),('second',1)]:diff(d,'reservoir','smooth',c,k)
data=load('physical_scores')+load('new_physical')+load('factor_wave')
for m in dict.fromkeys(r['mode'] for r in data):
 arr=np.array([float(x['wave']) for x in data if x['mode']==m])
 assert len(arr)==16
 print(m,round(100*arr.mean(),4))
