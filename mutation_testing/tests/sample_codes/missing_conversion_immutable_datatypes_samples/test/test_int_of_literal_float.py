import unittest

from ..code.int_of_literal_float import func


class TestIntOfLiteralFloat(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(), 1)
