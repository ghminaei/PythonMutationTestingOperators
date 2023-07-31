import unittest

from mutation_testing.tests.sample_codes.accessing_by_brackets.code.access_by_var import func


class TestAccessByVar(unittest.TestCase):
    def test_access_by_var(self):
        self.assertEqual(func(), 'value')
