import unittest

from ..code.int_of_literal_str import func


class TestIntOfLiteralStr(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(), 45)
