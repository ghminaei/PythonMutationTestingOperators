import unittest

from mutation_testing.tests.sample_codes.missing_conversion_to_list_samples.code.list_of_constants_sample import func


class TestListOfConstantsSample(unittest.TestCase):

    def test_list_of_constants_sample(self):
        self.assertEqual(func(), [1, 2, 3, 4])
