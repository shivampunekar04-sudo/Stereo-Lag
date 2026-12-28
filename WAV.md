# WAV experiments
From the repository root with Python 3.10 or later, use a directory where turn.wav
can be overwritten.

    python3 fixture.py
    python3 analyze.py turn.wav
    python3 consensus.py turn.wav
    python3 dropout.py
    python3 -m unittest

Compare the frame estimates to turn.csv. Each 256-sample window spans 5.333 ms.
The silent frame is blank. The other delays are −6, −3, +3 and +6.
The generator switches sources at frame boundaries without modeling motion.
Use a synchronous stereo 48 kHz signed 16-bit PCM file for another input.
Incomplete final windows are discarded. The assumed spacing is 60 mm.

For a stationary source, consensus requires the same delay on more than half
of all frames. The moving fixture returns None. dropout.csv gives the exact
probability of obtaining a vote when each independent frame is either correct
or rejected. A 60% acceptance rate becomes 73.3432% for nine frames, but
a 40% rate falls to 26.6568%. These probabilities exclude incorrect votes,
correlated noise and changing delays. They are analytical examples only.
