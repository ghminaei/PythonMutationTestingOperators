import unittest

from ..code.str_of_literal_int import func


class TestStrOfLiteralInt(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(), '1')
