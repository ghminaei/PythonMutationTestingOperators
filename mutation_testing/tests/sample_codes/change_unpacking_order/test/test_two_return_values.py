import unittest

from mutation_testing.tests.sample_codes.change_unpacking_order.code.two_return_values import func


class TestTwoReturnValues(unittest.TestCase):
    def test_two_return_values(self):
        name, age = func()
        self.assertEqual(name, "John")
        self.assertEqual(age, 30)

    def test_unwanted_return_value(self):
        name, _ = func()
        self.assertEqual(name, "John")
