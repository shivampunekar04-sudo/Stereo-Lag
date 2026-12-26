"""Normalized correlation with fixed overlap for every candidate."""
from math import sqrt, isfinite

def center(xs):
    mean = sum(xs)/len(xs)
    return [x-mean for x in xs]

def estimate(left, right, limit=8):
    n = len(left)
    if len(right)!=n or limit<1 or n-2*limit<16:
        raise ValueError('Need equal frames with at least 16 central samples')
    if not all(isfinite(x) for channel in (left,right) for x in channel):
        raise ValueError('Nonfinite sample')
    a = center(left[limit:n-limit])
    power = sum(x*x for x in a)
    scores = []
    for k in range(-limit,limit+1):
        b = center(right[limit+k:n-limit+k])
        norm = sqrt(power*sum(y*y for y in b))
        score = sum(x*y for x,y in zip(a,b))/norm if norm else 0
        scores.append((score,k))
    best, runner = sorted(scores,reverse=True)[:2]
    if best[0]<0.45 or best[0]-runner[0]<0.1:
        return None
    return best[1]
