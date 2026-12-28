"""Generate a synthetic five-frame direction change with a silent gap."""
import wave
import struct
from source import pair

def write(path):
    with wave.open(str(path),'wb') as w:
        w.setparams((2,2,48000,0,'NONE','not compressed'))
        for i,d in enumerate((-6,-3,None,3,6)):
            if d is None:
                w.writeframes(bytes(1024))
                continue
            a,b=pair(d,noise=.1,seed=i)
            w.writeframes(b''.join(struct.pack('<hh',round(x*4000),round(y*4000))
                                   for x,y in zip(a,b)))

if __name__=='__main__':
    write('turn.wav')
