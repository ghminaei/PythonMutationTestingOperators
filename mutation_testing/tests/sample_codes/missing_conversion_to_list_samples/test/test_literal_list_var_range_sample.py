import unittest

from ..code.literal_list_var_range_sample import func


class TestLiteralListVarRangeSample(unittest.TestCase):

    def test_literal_list_var_range_sample(self):
        self.assertEqual(func(), [20, 22, 24, 26, 28, 30, 32, 34, 36, 38])
