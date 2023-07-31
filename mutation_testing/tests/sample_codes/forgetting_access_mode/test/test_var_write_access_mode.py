import unittest
import os

from mutation_testing.tests.sample_codes.forgetting_access_mode.code.var_write_access_mode import func


class TestWriteAccessMode(unittest.TestCase):

    def test_write_access_mode(self):
        func()
        with open('test.txt', 'r') as f:
            self.assertEqual(f.read(), 'Hello, world!')

    def tearDown(self):
        if os.path.exists('test.txt'):
            os.remove('test.txt')
