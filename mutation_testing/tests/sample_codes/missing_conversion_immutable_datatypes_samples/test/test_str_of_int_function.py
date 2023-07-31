import unittest

from mutation_testing.tests.sample_codes.missing_conversion_immutable_datatypes_samples.code.str_of_int_function \
    import func


class TestStrOfIntFunction(unittest.TestCase):
    def test_func(self):
        self.assertGreaterEqual(func(), '0')
