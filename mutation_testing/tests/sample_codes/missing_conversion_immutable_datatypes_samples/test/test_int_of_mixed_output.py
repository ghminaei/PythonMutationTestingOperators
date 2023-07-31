import unittest

from mutation_testing.tests.sample_codes.missing_conversion_immutable_datatypes_samples.code.int_of_mixed_output \
    import func


class TestIntOfMixedOutput(unittest.TestCase):
    def test_func(self):
        self.assertIn(func(), ['abc', 123])

