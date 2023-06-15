import unittest

from ..code.str_of_int_function import func


class TestStrOfIntFunction(unittest.TestCase):
    def test_func(self):
        self.assertGreaterEqual(func(), '0')
