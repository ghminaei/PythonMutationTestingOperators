import unittest

from ..code.var_list_var_map_sample import func


class TestVarListVarMapSample(unittest.TestCase):

    def test_var_list_var_map_sample(self):
        self.assertEqual(func(), [2, 4, 6, 8])
