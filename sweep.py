from source import pair
from lag import estimate

def sweep(noise):
    exact = rejected = 0
    for delay in range(-8,9):
        for trial in range(50):
            k = estimate(*pair(delay,noise,(delay+8)*50+trial))
            exact += k==delay
            rejected += k is None
    return exact,rejected,850-exact-rejected

if __name__=='__main__':
    print('noise_std,exact,rejected,wrong')
    for noise in [0,.25,.75,1,1.5]:
        print(noise,*sweep(noise),sep=',')
