import unittest
from dropout import availability

class Availability(unittest.TestCase):
    def test_three(self):
        self.assertAlmostEqual(availability(3,.8),.896)

    def test_odd(self):
        for n in range(1,50,2):
            for p in (0,.1,.2,.5,1):
                self.assertAlmostEqual(availability(n,p)+availability(n,1-p),1)

    def test_ties(self):
        self.assertEqual(availability(2,.5),.25)
