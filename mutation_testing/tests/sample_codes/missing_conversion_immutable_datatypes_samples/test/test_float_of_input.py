import unittest
from unittest.mock import patch

from ..code.float_of_input import func


class TestFloatOfInput(unittest.TestCase):

    @patch('builtins.input', lambda *args: '1.3')
    def test_func(self):
        self.assertEqual(func(), 1.3)
