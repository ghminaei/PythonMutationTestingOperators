import unittest

from mutation_testing.tests.sample_codes.delete_function_argument.code.func_args import func


class TestFuncArgs(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(1, 2, 3, 4, 5), 15)
