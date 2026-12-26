from random import Random

def pair(delay, noise=0.25, seed=0):
    rng = Random(seed)
    x = [rng.gauss(0,1) for _ in range(320)]
    if abs(delay)>32:
        raise ValueError('Delay exceeds simulated padding')
    left = [x[i]+rng.gauss(0,noise) for i in range(32,288)]
    right = [x[i-delay]+rng.gauss(0,noise) for i in range(32,288)]
    return left,right
