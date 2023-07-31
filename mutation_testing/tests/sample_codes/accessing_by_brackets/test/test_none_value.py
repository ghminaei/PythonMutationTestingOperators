import unittest

from mutation_testing.tests.sample_codes.accessing_by_brackets.code.none_value import func


class TestNoneValue(unittest.TestCase):
    def test_none_value(self):
        self.assertEqual(func(), None)
