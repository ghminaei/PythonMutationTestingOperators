import unittest

from mutation_testing.tests.sample_codes.delete_function_argument.code.func_kwargs import func


class TestFuncKwargs(unittest.TestCase):
    def test_func(self):
        self.assertEqual(func(a=1), 'a is found')
        self.assertEqual(func(b=1), 'b is found')
        self.assertEqual(func(c=1), 'neither a nor b is found')
        self.assertEqual(func(a=1, b=2), 'a is found')
        self.assertEqual(func(b=1, a=2), 'a is found')
