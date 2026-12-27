import unittest
from fractional import sweep,frame

class Fractional(unittest.TestCase):
    def test_interpolation(self):
        a,b = frame(.25,5)
        self.assertAlmostEqual(b[1],.75*a[1]+.25*a[0])
        with self.assertRaises(ValueError):
            frame(9,5)

    def test_grid(self):
        rows = list(sweep())
        self.assertEqual(len(rows),65)
        for delay,accepted,rejected,error in rows:
            self.assertEqual(accepted+rejected,20)
            if delay.is_integer():
                self.assertEqual((accepted,error),(20,0))
            if error is not None:
                self.assertLessEqual(error,.5)
