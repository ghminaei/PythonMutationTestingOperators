import unittest
import os

from ..code.default_access_mode import func


class TestDefaultAccessMode(unittest.TestCase):
    def setUp(self):
        with open('test.txt', 'w') as f:
            f.write('Hi')

    def test_default_access_mode(self):
        self.assertEqual(func(), 'Hi')

    def tearDown(self):
        if os.path.exists('test.txt'):
            os.remove('test.txt')
