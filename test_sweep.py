from pathlib import Path
import subprocess
import sys
import unittest

class Regression(unittest.TestCase):
    def test_replay(self):
        output = subprocess.check_output([sys.executable,'sweep.py'],text=True)
        self.assertEqual(output,Path('results.csv').read_text())
