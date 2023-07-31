import unittest
import os

from mutation_testing.tests.sample_codes.forgetting_access_mode.code.write_read_function_call import func


class TestWriteReadFunctionCall(unittest.TestCase):
    def test_write_read_function_call(self):
        self.assertEqual(func(), 'Hello, world!')

    def tearDown(self):
        if os.path.exists('test.txt'):
            os.remove('test.txt')
