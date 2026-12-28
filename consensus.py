"""Require an absolute majority of all frames, including rejections."""
from collections import Counter

def stationary(delays):
    counts=Counter(delays)
    if not counts:
        return None
    delay,hits=counts.most_common(1)[0]
    return delay if hits*2>sum(counts.values()) else None

if __name__=='__main__':
    import sys
    from analyze import rows
    print(stationary(row[2] for row in rows(sys.argv[1])))
