import unittest

from ..code.access_by_var import func


class TestAccessByVar(unittest.TestCase):
    def test_access_by_var(self):
        self.assertEqual(func(), 'value')
