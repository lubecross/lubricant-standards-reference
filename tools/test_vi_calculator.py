import unittest
from vi_calculator import calculate_vi


class ViCalculatorTests(unittest.TestCase):
    def test_table_and_boundary_70_exact(self):
        # KV100 == 70.0 MUST use Table 1 (L=4905, H=1558), matching ASTM D2270 & mainline tool-math.js
        self.assertEqual(round(calculate_vi(1608.0, 70.0)), 99)
        self.assertEqual(round(calculate_vi(46.0, 6.8)), 102)
        self.assertEqual(round(calculate_vi(68.0, 10.9)), 151)
        self.assertEqual(round(calculate_vi(100.0, 11.4)), 100)

    def test_above_70_uses_polynomial(self):
        # At Y=80 cSt: H = 1928.76, L = 6303.52 -> KV40=2000 gives VI=98 (<100), KV40=1800 gives VI>100
        self.assertEqual(round(calculate_vi(2000.0, 80.0)), 98)
        self.assertGreater(calculate_vi(1800.0, 80.0), 100.0)

    def test_rejects_invalid_inputs(self):
        with self.assertRaises(ValueError):
            calculate_vi(10.0, 1.9)
        with self.assertRaises(ValueError):
            calculate_vi(10.0, 10.0)


if __name__ == '__main__':
    unittest.main()
