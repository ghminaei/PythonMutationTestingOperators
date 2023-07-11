import unittest

from ..code.for_on_items import func


class TestForOnItems(unittest.TestCase):
    def test_for_on_items(self):
        self.assertEqual(func(), ['value1', ['value2'], 3])
