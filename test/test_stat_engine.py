#tests folder is used to verify correctness of the statistical engine using unittest.
import unittest
from src.stat_engine import StatEngine

class TestStatEngine(unittest.TestCase):
    def test_mean_accuracy(self):
        engine = StatEngine([10, 20, 30])
        self.assertEqual(engine.get_mean(), 20.0)

    def test_median_even_odd(self):
        self.assertEqual(StatEngine([1, 3, 2]).get_median(), 2)
        self.assertEqual(StatEngine([1, 2, 3, 4]).get_median(), 2.5)

    def test_empty_list_error(self):
        with self.assertRaises(ValueError):
            StatEngine([])

    def test_mixed_types(self):
        engine = StatEngine([1, '2', None, 3])
        self.assertEqual(engine.get_mean(), 2.0)