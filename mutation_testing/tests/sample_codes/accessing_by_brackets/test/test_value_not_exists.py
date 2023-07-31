import unittest

from mutation_testing.tests.sample_codes.accessing_by_brackets.code.value_not_exists import func


class TestValueNotExists(unittest.TestCase):
    def test_value_not_exists(self):
        self.assertEqual(func('key1'), 'value1')
        self.assertEqual(func('test'), None)
