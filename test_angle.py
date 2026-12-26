import unittest
from angle import bearing

class Geometry(unittest.TestCase):
    def test_center(self):
        self.assertEqual(bearing(0),0)

    def test_known_angle(self):
        self.assertAlmostEqual(bearing(-1,686/48000),-30)

    def test_bounds(self):
        for d in [-9,9]:
            with self.assertRaises(ValueError):
                bearing(d)
