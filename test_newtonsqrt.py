import math
import unittest
import newtonsqrt as m

class T(unittest.TestCase):
    def test_two(self):
        self.assertAlmostEqual(m.newton_sqrt(2), math.sqrt(2), places=9)

    def test_nine(self):
        self.assertAlmostEqual(m.newton_sqrt(9), 3.0, places=9)

    def test_negative(self):
        with self.assertRaises(ValueError):
            m.newton_sqrt(-1)


    def test_cbrt(self):
        self.assertAlmostEqual(m.newton_cbrt(27), 3.0, places=6)

if __name__ == "__main__":
    unittest.main()
