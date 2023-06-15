import unittest

from ..code.list_of_constants_sample import func


class TestListOfConstantsSample(unittest.TestCase):

    def test_list_of_constants_sample(self):
        self.assertEqual(func(), [1, 2, 3, 4])
