import unittest
from .utils import get_ast_nodes


class BaseOperatorTest(unittest.TestCase):
    def setUp(self):
        self.base_samples_path = 'mutation_testing/tests/sample_codes'
        self.code_folder_name = 'code'

    def set_mutation_operator(self, mutation_operator):
        self.mutation_operator = mutation_operator

    def build_sample_path(self, path=''):
        self.sample_path = self.base_samples_path + '/' + path + '/' + self.code_folder_name

    def get_detected_nodes(self, file_name):
        file_path = self.sample_path + '/' + file_name
        sample_code = None
        with open(file_path, "r") as source_code_file:
            sample_code = source_code_file.read()

        print(file_path)
        if not sample_code:
            self.fail('Sample code not found')
        ast_nodes = get_ast_nodes(file_path)
        mutation_operator = self.mutation_operator
        detected = []
        for ast_node in ast_nodes:
            if mutation_operator.is_pattern(ast_node):
                detected.append(ast_node)
        return detected
