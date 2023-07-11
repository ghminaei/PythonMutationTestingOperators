import unittest

from ..code.var_dict import func


class TestVarDict(unittest.TestCase):
    def test_var_dict(self):
        self.assertEqual(func(), 'value1')
