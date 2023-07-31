import unittest

from mutation_testing.tests.sample_codes.accessing_by_brackets.code.var_dict import func


class TestVarDict(unittest.TestCase):
    def test_var_dict(self):
        self.assertEqual(func(), 'value1')
