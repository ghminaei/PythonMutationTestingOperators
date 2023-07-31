import unittest

from \
    mutation_testing.tests.sample_codes.missing_conversion_immutable_datatypes_samples.code.int_of_literal_float \
    import func


class TestIntOfLiteralFloat(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(), 1)
