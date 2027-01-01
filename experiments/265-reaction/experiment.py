from sim import *
if __name__=='__main__':
    jobs=[]
    for s in range(401,409):
        for k in ['patches','bands','curved','random','three','uniform']:
            modes=['wide','signed','fixed','localwide']
            if k in ['patches','curved']:modes+=['narrow','inhibit','excite','zero']
            for m in modes:
                jobs.append((s,k,m,.14 if m=='signed' else .16,1 if m in ('inhibit','excite') else .7,s==401 and m=='wide'))
    execute('test',jobs)
