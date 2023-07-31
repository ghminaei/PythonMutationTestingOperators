import unittest
import os

from mutation_testing.tests.sample_codes.forgetting_access_mode.code.binary_read_access_mode import func


class TestBinaryReadAccessMode(unittest.TestCase):

    def setUp(self) -> None:
        with open('test.txt', 'wb') as f:
            f.write(b'Hello, world!')

    def test_binary_read_access_mode(self):
        self.assertEqual(func(), b'Hello, world!')

    def tearDown(self):
        if os.path.exists('test.txt'):
            os.remove('test.txt')
