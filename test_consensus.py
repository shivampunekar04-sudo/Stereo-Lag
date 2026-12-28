from consensus import stationary
import unittest,itertools

class Majority(unittest.TestCase):
    def test_vote(self):
        for n in range(7):
            for x in itertools.product((None,-1,0,1),repeat=n):
                expected=next((v for v in (-1,0,1) if x.count(v)>n/2),None)
                self.assertEqual(stationary(iter(x)),expected)
