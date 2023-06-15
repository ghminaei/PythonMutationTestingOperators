import unittest

from ..code.literal_list_map_sample import func


class TestLiteralListMapSample(unittest.TestCase):

    def test_literal_list_map_sample(self):
        self.assertEqual(func(), [2, 4, 6, 8])
