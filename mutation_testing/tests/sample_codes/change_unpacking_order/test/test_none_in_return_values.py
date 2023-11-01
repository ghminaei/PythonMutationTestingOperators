import unittest

from mutation_testing.tests.sample_codes.change_unpacking_order.code.none_in_return_values import func


class TestNoneInReturnValues(unittest.TestCase):
    def test_none_in_return_values(self):
        x, y = func()
        self.assertEqual(x, 125)
        self.assertIsNone(y)

    def test_unwanted_return_value(self):
        x, _ = func()
        self.assertEqual(x, 125)
