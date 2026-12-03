import unittest
from counts import total_count
class Counts(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(5, total_count([2, 3]))
        self.assertEqual(0, total_count([]))
    def test_invalid(self):
        for value in [True, "2", -1]:
            with self.subTest(value=value):
                with self.assertRaises((TypeError, ValueError)):
                    total_count([value])
