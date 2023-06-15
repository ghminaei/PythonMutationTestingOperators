import unittest

from ..code.str_of_mixed_output import func


class TestStrOfMixedOutput(unittest.TestCase):
    def test_func(self):
        self.assertIn(func(), ['1', 'a'])
