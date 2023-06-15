import unittest

from ..code.str_of_literal_float import func


class TestStrOfLiteralFloat(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(), '1.0')
