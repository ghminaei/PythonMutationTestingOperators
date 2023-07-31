import unittest

from mutation_testing.tests.sample_codes.missing_conversion_immutable_datatypes_samples.code.float_of_str import func


class TestFloatOfStr(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(), 1.4)
