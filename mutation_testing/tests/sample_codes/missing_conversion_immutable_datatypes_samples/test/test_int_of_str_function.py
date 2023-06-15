import unittest

from ..code.int_of_str_function import func


class TestIntOfStrFunction(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(), 123)

