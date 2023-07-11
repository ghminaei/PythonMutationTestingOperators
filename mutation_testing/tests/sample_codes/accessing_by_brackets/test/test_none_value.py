import unittest

from ..code.none_value import func


class TestNoneValue(unittest.TestCase):
    def test_none_value(self):
        self.assertEqual(func(), None)
