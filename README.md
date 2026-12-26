# Stereo Lag
Which microphone heard a broadband sound first? Estimate arrival delay from 256 synthetic samples per channel.

## Noise experiment
Each row covers 17 delays × 50 independent seeds. Noise standard deviation is relative to a unit RMS source.

| Noise | Exact | Rejected | Wrong |
|---:|---:|---:|---:|
| 0 | 850 | 0 | 0 |
| 0.25 | 850 | 0 | 0 |
| 0.75 | 850 | 0 | 0 |
| 1 | 726 | 124 | 0 |
| 1.5 | 2 | 848 | 0 |

## Run
Use Python 3.10+ with no packages. On Windows substitute py for python3.

    python3 demo.py 4
    python3 demo.py -4
    python3 sweep.py
    python3 -m unittest -v

Four samples at 48 kHz give 83.33 µs and +28.45° from broadside.
Positive means the right channel receives the sound later.

## Method
For each integer lag from −8 to +8, compare the central 240 left samples with a shifted
right window. Remove each mean and normalize by both vector lengths. Reject peaks below
0.45 or less than 0.1 above the runner-up. These are demonstration thresholds.
With 60 mm spacing and 343 m/s sound speed, angle = asin(delay × 343 / (48000 × 0.06)).
The simulated source is broadband Gaussian noise with independent channel noise.
No microphones were used. Fractional delays, room reflections, front/back ambiguity
and clock drift limit real performance. A rejected estimate is not a zero-degree result.
