import unittest

from ..code.access_by_str import func


class TestAccessByStr(unittest.TestCase):
    def test_access_by_str(self):
        self.assertEqual(func(), ('value', 'value2', 3))

