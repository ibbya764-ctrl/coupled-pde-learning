from sim import *
if __name__=='__main__':
    execute('transfer',[(s,k,m,.16,.7,s==501 and m=='freeze') for s in range(501,509) for k in ('remix','ramp') for m in ('freeze','scramble','localwide')])
