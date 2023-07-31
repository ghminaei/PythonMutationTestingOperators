import unittest
import os

from mutation_testing.tests.sample_codes.forgetting_encoding.code.file_reading_encoding import func


class TestFileReadingEncoding(unittest.TestCase):
    def setUp(self) -> None:
        with open('test.txt', 'w') as f:
            f.write('test')

    def test_file_reading_encoding(self):
        self.assertEqual(func(), 'test')

    def tearDown(self) -> None:
        if os.path.exists('test.txt'):
            os.remove('test.txt')
