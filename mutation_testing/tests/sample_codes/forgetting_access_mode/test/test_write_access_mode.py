import unittest

from ..code.write_access_mode import func


class TestWriteAccessMode(unittest.TestCase):

    def test_write_access_mode(self):
        func()
        with open('test.txt', 'r') as f:
            self.assertEqual(f.read(), 'Hello, world!')
