"""Stream complete stereo frames, rejecting truncated PCM payloads."""
import wave
from struct import iter_unpack

def frames(path, size=256):
    if size < 32:
        raise ValueError('Need at least 32 samples')
    with wave.open(str(path),'rb') as w:
        if (w.getnchannels(),w.getsampwidth(),w.getframerate()) != (2,2,48000):
            raise ValueError('Expected 48 kHz 16-bit stereo PCM')
        remaining = w.getnframes()
        while remaining:
            count = min(size,remaining)
            raw = w.readframes(count)
            if len(raw)!=4*count:
                raise ValueError('Truncated WAV')
            remaining -= count
            if count==size:
                yield tuple(zip(*iter_unpack('<hh',raw)))
