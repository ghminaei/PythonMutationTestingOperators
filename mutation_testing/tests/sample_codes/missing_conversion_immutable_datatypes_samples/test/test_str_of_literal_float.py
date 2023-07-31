import unittest

from mutation_testing.tests.sample_codes.missing_conversion_immutable_datatypes_samples.code.str_of_literal_float \
    import func


class TestStrOfLiteralFloat(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(), '1.0')
