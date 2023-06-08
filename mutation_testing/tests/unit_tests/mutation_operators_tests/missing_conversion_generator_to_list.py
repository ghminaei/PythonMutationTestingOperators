from .base_operator_test import BaseOperatorTest
from mutation_testing.mutation_operators import MissingConversionGeneratorToList
from .utils import get_ast_nodes


class TestConversionGeneratorToList(BaseOperatorTest):
    def setUp(self):
        super().setUp()
        self.build_sample_path('missing_conversion_to_list_samples')

    def get_detected_nodes(self, file_name):
        file_path = self.sample_path + '/' + file_name
        sample_code = None
        with open(file_path, "r") as source_code_file:
            sample_code = source_code_file.read()

        print(file_path)
        if not sample_code:
            self.fail('Sample code not found')
        ast_nodes = get_ast_nodes(file_path)
        mutation_operator = MissingConversionGeneratorToList()
        detected = []
        for ast_node in ast_nodes:
            if mutation_operator.is_pattern(ast_node):
                detected.append(ast_node)
        return detected

    def test_literal_list_and_map_exist(self):
        detected = self.get_detected_nodes('literal_list_map_sample.py')
        self.assertEqual(len(detected), 1)
        self.assertEqual(detected[0].func.id, 'list')

        mutated_code = MissingConversionGeneratorToList.mutate(detected[0])
        self.assertEqual(mutated_code.func.id, 'map')

    def test_literal_list_and_var_map(self):
        detected = self.get_detected_nodes('literal_list_var_map_sample.py')
        self.assertEqual(len(detected), 1)
        self.assertEqual(detected[0].func.id, 'list')

        mutated_code = MissingConversionGeneratorToList.mutate(detected[0])
        self.assertEqual(mutated_code.func.id, 'map')

    def test_literal_list_and_var_range(self):
        detected = self.get_detected_nodes('literal_list_var_range_sample.py')
        self.assertEqual(len(detected), 1)
        self.assertEqual(detected[0].func.id, 'list')

        mutated_code = MissingConversionGeneratorToList.mutate(detected[0])
        self.assertEqual(mutated_code.func.id, 'range')

    def test_var_list_and_var_map(self):
        detected = self.get_detected_nodes('var_list_var_map_sample.py')
        self.assertEqual(len(detected), 1)
        self.assertEqual(detected[0].func.id, 'list')

        mutated_code = MissingConversionGeneratorToList.mutate(detected[0])
        self.assertEqual(mutated_code.func.id, 'map')

    def test_list_of_constants(self):
        detected = self.get_detected_nodes('list_of_constants_sample.py')
        self.assertEqual(len(detected), 0)
