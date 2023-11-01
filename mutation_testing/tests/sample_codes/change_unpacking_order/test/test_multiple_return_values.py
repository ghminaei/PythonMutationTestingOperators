import unittest

from mutation_testing.tests.sample_codes.change_unpacking_order.code.multiple_return_values import func


class TestMultipleReturnValues(unittest.TestCase):
    def test_multiple_return_values(self):
        x, y, z = func()
        self.assertEqual(x, 10)
        self.assertEqual(y, 20)
        self.assertEqual(z, 30)

    def test_unwanted_return_value(self):
        x, _, z = func()
        self.assertEqual(x, 10)
        self.assertEqual(z, 30)

