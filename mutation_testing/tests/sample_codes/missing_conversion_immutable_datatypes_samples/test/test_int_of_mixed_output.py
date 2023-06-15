import unittest

from ..code.int_of_mixed_output import func


class TestIntOfMixedOutput(unittest.TestCase):
    def test_func(self):
        self.assertIn(func(), ['abc', 123])

