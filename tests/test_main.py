import unittest

from main import trim

class TestTask1(unittest.TestCase):
    def test_original_list_order_preserved(self):
        values = [9, 1, 2, 8]
        trim(values, 1)
        self.assertEqual(values, [9, 1, 2, 8])

    def test_k_zero(self):
        values = [4, 1, 3, 2]
        mean, greater_count, low, high = trim(values, 0)
        self.assertAlmostEqual(mean, 2.5, delta=0.000001)
        self.assertEqual(greater_count, 2)
        self.assertEqual(low, 1)
        self.assertEqual(high, 4)



