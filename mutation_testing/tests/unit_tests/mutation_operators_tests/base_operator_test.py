import unittest


class BaseOperatorTest(unittest.TestCase):
    def setUp(self):
        self.base_samples_path = 'mutation_testing/tests/sample_codes'

    def build_sample_path(self, path=''):
        self.sample_path = self.base_samples_path + '/' + path
