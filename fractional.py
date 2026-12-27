"""Probe the integer estimator between sample positions with linear interpolation."""
from random import Random
from math import floor
from lag import estimate

def frame(delay,seed):
    if not -8 <= delay <= 8:
        raise ValueError('Outside search window')
    r = Random(seed)
    x = [r.gauss(0,1) for _ in range(272)]
    whole = floor(delay)
    fraction = delay-whole
    return x[8:264],[(1-fraction)*x[i]+fraction*x[i-1]
                     for i in range(8-whole,264-whole)]

def sweep():
    for quarter in range(-32,33):
        delay = quarter/4
        estimates = [estimate(*frame(delay,s)) for s in range(20)]
        errors = [abs(k-delay) for k in estimates if k is not None]
        yield delay,len(errors),20-len(errors),max(errors,default=None)

if __name__=='__main__':
    import csv,sys
    out = csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['delay','accepted','rejected','max_error_samples'])
    out.writerows(sweep())
