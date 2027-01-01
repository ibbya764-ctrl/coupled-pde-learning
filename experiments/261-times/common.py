import numpy as np, csv
from multiprocessing import Pool
def err(x,y):return np.linalg.norm(x-y)/np.linalg.norm(y)
