"""Exact binomial availability when good frames agree and others abstain."""
from math import comb

def availability(n,p):
    if n<1 or not 0<=p<=1:
        raise ValueError('Invalid frame count or acceptance probability')
    return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(n//2+1,n+1))

if __name__=='__main__':
    print('frames,p40,p60,p80')
    for n in (1,3,5,9,17,33):
        print(n,*(round(availability(n,p),6) for p in (.4,.6,.8)),sep=',')
