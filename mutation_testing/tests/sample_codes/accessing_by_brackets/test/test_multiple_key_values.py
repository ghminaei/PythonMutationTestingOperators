import unittest

from ..code.multiple_key_values import func


class TestMultipleKeyValues(unittest.TestCase):
    def test_multiple_key_values(self):
        self.assertEqual(func(), 'value2')
