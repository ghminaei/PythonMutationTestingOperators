import unittest

from mutation_testing.tests.sample_codes.accessing_by_brackets.code.multiple_key_values import func


class TestMultipleKeyValues(unittest.TestCase):
    def test_multiple_key_values(self):
        self.assertEqual(func(), 'value2')
