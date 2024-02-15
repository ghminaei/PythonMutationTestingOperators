import unittest

from mutation_testing.tests.sample_codes.delete_conversion_functions.code.num_to_str import int_to_str


class TestNumToStr(unittest.TestCase):
    def test_int_to_str(self):
        self.assertEqual(int_to_str(42), "42")
        self.assertEqual(int_to_str(0), "0")
        self.assertEqual(int_to_str(-42), "-42")
        self.assertEqual(int_to_str(0.5), "0.5")
