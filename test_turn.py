import tempfile, pathlib, subprocess, sys, unittest
from fixture import write
from analyze import rows

class MovingSource(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=pathlib.Path(tmp)/'turn.wav'
            write(p)
            self.assertEqual([r[2] for r in rows(p)],[-6,-3,None,3,6])
            output=subprocess.check_output([sys.executable,'analyze.py',str(p)],text=True)
            self.assertEqual(output,pathlib.Path('turn.csv').read_text())
