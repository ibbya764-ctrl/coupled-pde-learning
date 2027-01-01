from learn import batch
if __name__=='__main__':
    batch('results',range(701,713),[(n,k) for n in [2,5,-5] for k in [1,2,4]],320)
