from .base_operator_test import BaseOperatorTest
from mutation_testing.mutation_operators import MissingConversionGeneratorToList


class TestConversionGeneratorToList(BaseOperatorTest):
    def setUp(self):
        super().setUp()
        self.build_sample_path('missing_conversion_to_list_samples')
        self.set_mutation_operator(MissingConversionGeneratorToList())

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

    def test_literal_list_and_range_exist(self):
        detected = self.get_detected_nodes('literal_list_range_sample.py')
        self.assertEqual(len(detected), 1)
        self.assertEqual(detected[0].func.id, 'list')

        mutated_code = MissingConversionGeneratorToList.mutate(detected[0])
        self.assertEqual(mutated_code.func.id, 'range')
