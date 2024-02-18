import unittest

from mutation_testing.tests.sample_codes.delete_function_argument.code.func_multiple_default_args import func


class TestFuncMultipleArgs(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(1, 1, 1), 3)
        self.assertEqual(func(1), 6)
        self.assertEqual(func(val2=4, val1=1), 8)
