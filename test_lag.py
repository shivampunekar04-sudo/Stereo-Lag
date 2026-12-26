import unittest
from source import pair
from lag import estimate

class Lag(unittest.TestCase):
    def test_sign_and_scale(self):
        for d in range(-8,9):
            a,b = pair(d)
            self.assertEqual(estimate(a,[2*x+5 for x in b]),d)
            self.assertEqual(estimate(b,a),-d)

    def test_repeating(self):
        x = [1,-1]*128
        self.assertIsNone(estimate(x,x))

    def test_dc(self):
        self.assertIsNone(estimate([1]*64,[2]*64))

    def test_bad_frames(self):
        for a,b in [([],[]),([0]*50,[0]*60),([float('nan')]*50,[1]*50)]:
            with self.assertRaises(ValueError):
                estimate(a,b)
