import unittest
from unittest.mock import patch

from mutation_testing.tests.sample_codes.missing_conversion_immutable_datatypes_samples.code.int_of_input import func


class TestIntOfInput(unittest.TestCase):

    @patch('builtins.input', lambda *args: '1')
    def test_func(self):
        self.assertEqual(func(), 1)
