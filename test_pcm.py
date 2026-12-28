import tempfile, pathlib, wave, unittest
from pcm import frames

class Reader(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path=pathlib.Path(tmp.name)/'test.wav'

    def save(self,n=2,width=2,rate=48000):
        with wave.open(str(self.path),'wb') as w:
            w.setparams((n,width,rate,0,'NONE','PCM'))
            w.writeframes(bytes([0,128,255,127])*257)

    def test_endian_and_tail(self):
        self.save()
        self.assertEqual(list(frames(self.path)),[((-32768,)*256,(32767,)*256)])

    def test_formats(self):
        for args in [(1,2,48000),(2,1,48000),(2,2,44100)]:
            self.save(*args)
            with self.assertRaises(ValueError):
                list(frames(self.path))

    def test_truncated(self):
        self.save()
        self.path.write_bytes(self.path.read_bytes()[:-1])
        with self.assertRaises(ValueError):
            list(frames(self.path))
