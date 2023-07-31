import unittest

from mutation_testing.tests.sample_codes.missing_conversion_to_list_samples.code.literal_list_map_sample import func



class TestLiteralListMapSample(unittest.TestCase):

    def test_literal_list_map_sample(self):
        self.assertEqual(func(), [2, 4, 6, 8])
