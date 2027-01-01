from online import *
def trial(args):return run(*args)
if __name__=='__main__':
    cases=[('frozen',0),('live',.05),('slow',.05),('scalar',.05),('random',.05)]
    with Pool(3) as pool,open('returns.csv','w') as f,open('fresh.csv','w') as g:
        a=csv.writer(f);b=csv.writer(g)
        cols='seed twist mode rate shock'.split()
        a.writerow(cols+'step error norm drift'.split());b.writerow(cols+[0,64,128,256])
        for rows,tests in pool.imap(trial,[(s,k,m,lr,d) for s in range(1301,1313) for k in [1,0] for d in [1,0] for m,lr in cases]):
            a.writerows(rows);b.writerow(tests);f.flush();g.flush()
