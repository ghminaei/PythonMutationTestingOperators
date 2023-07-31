import unittest

from mutation_testing.tests.sample_codes.forgetting_encoding.code.default_encoding import func


class TestDefaultEncoding(unittest.TestCase):
    def test_default_encoding(self):
        self.assertEqual(func(), b'test')
