import unittest

from ..code.dict_in_dict import func


class TestDictInDict(unittest.TestCase):
    def test_dict_in_dict(self):
        self.assertEqual(func(), 'value2')
