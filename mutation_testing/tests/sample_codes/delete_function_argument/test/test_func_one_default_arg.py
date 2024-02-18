import unittest

from mutation_testing.tests.sample_codes.delete_function_argument.code.func_one_default_arg import func


class TestFuncOneDefaultArg(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(1, 2), 3)
        self.assertEqual(func(1), 3)
        self.assertEqual(func(val1=1), 3)
        self.assertEqual(func(val2=1, val1=1), 2)
