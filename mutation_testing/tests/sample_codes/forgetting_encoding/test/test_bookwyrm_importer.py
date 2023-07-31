import unittest
import os

from mutation_testing.tests.sample_codes.forgetting_encoding.code.bookwyrm_importer import post


class TestBookwyrmImporter(unittest.TestCase):
    def test_bookwyrm_importer(self):
        csv_file = open('test.csv', 'w')
        csv_file.write('test, 4, 3')
        request = {
            'csv_file': csv_file,
            'source': 'Lib1'
        }
        self.assertEqual(post(request).tell(), 10)
        csv_file.close()

    def tearDown(self) -> None:
        if os.path.exists('test.csv'):
            os.remove('test.csv')
