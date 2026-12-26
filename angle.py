from math import degrees, asin

def bearing(samples, spacing=0.06, rate=48000):
    if rate<=0 or spacing<=0:
        raise ValueError('Invalid geometry')
    ratio = 343*samples/(rate*spacing)
    if abs(ratio)>1:
        raise ValueError('Impossible path difference')
    return degrees(asin(ratio))
