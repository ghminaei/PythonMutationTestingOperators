import unittest
import os

from mutation_testing.tests.sample_codes.forgetting_access_mode.code.append_function_call import func


class TestAppendFunctionCall(unittest.TestCase):

    def test_append_access_mode(self):
        func()
        with open('test.txt', 'r') as f:
            self.assertEqual(f.read(), '0\n1\n2\n')

    def tearDown(self):
        if os.path.exists('test.txt'):
            os.remove('test.txt')
