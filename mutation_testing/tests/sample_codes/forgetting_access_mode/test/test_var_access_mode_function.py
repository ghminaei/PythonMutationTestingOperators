import unittest
import os

from mutation_testing.tests.sample_codes.forgetting_access_mode.code.var_access_mode_function import func


class TestVarAccessModeFunction(unittest.TestCase):
    def setUp(self) -> None:
        with open('test.txt', 'w') as f:
            f.write('Hi')

    def test_var_access_mode_function(self):
        self.assertIn(func(), ['wrote to file', 'read from file'])

    def tearDown(self):
        if os.path.exists('test.txt'):
            os.remove('test.txt')