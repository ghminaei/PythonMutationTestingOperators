import unittest

from ..code.float_of_str import func


class TestFloatOfStr(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(), 1.4)
