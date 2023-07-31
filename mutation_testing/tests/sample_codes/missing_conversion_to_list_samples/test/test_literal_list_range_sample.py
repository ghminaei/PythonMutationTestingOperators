import unittest

from mutation_testing.tests.sample_codes.missing_conversion_to_list_samples.code.literal_list_range_sample import func


class TestLiteralListRangeSample(unittest.TestCase):

    def test_literal_list_range_sample(self):
        self.assertEqual(func(), [20, 22, 24, 26, 28, 30, 32, 34, 36, 38])
