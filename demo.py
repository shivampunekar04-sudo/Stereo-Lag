import sys
from source import pair
from lag import estimate
from angle import bearing

if __name__ == '__main__':
    delay = int(sys.argv[1]) if len(sys.argv)>1 else 4
    k = estimate(*pair(delay))
    if k is None:
        print('Ambiguous or weak correlation')
    else:
        print(f'Right delay {k:+d} samples | {k/48*1000:.2f} us | {bearing(k):+.2f} degrees')
