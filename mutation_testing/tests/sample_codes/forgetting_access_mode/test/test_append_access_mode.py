import unittest
import os

from mutation_testing.tests.sample_codes.forgetting_access_mode.code.append_access_mode import func


class TestWriteAccessMode(unittest.TestCase):
    def setUp(self) -> None:
        with open('test.txt', 'w') as f:
            f.write('Hi\t')

    def test_write_access_mode(self):
        func()
        with open('test.txt', 'r') as f:
            self.assertEqual(f.read(), 'Hi\tHello, world!')

    def tearDown(self):
        if os.path.exists('test.txt'):
            os.remove('test.txt')
