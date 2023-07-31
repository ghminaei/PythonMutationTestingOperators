import unittest

from mutation_testing.tests.sample_codes.missing_conversion_immutable_datatypes_samples.code.int_of_literal_str import \
    func


class TestIntOfLiteralStr(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(), 45)
