from .base_operator_test import BaseOperatorTest
from mutation_testing.mutation_operators import MissingConversionImmutableDatatypes


class TestConversionImmutableDatatypes(BaseOperatorTest):
    def setUp(self):
        super().setUp()
        self.build_sample_path('missing_conversion_immutable_datatypes_samples')
        self.set_mutation_operator(MissingConversionImmutableDatatypes())

    def test_float_of_input(self):
        detected = self.get_detected_nodes('float_of_input.py')
        self.assertEqual(len(detected), 1)

    def test_float_of_str(self):
        detected = self.get_detected_nodes('float_of_str.py')
        self.assertEqual(len(detected), 1)

    def test_int_of_input(self):
        detected = self.get_detected_nodes('int_of_input.py')
        self.assertEqual(len(detected), 1)

    def test_int_of_literal_float(self):
        detected = self.get_detected_nodes('int_of_literal_float.py')
        self.assertEqual(len(detected), 1)

    def test_int_of_literal_str(self):
        detected = self.get_detected_nodes('int_of_literal_str.py')
        self.assertEqual(len(detected), 1)

    def test_int_of_mixed_output(self):
        detected = self.get_detected_nodes('int_of_mixed_output.py')
        self.assertEqual(len(detected), 1)

    def test_int_of_str_function(self):
        detected = self.get_detected_nodes('int_of_str_function.py')
        self.assertEqual(len(detected), 1)

    def test_str_of_int_function(self):
        detected = self.get_detected_nodes('str_of_int_function.py')
        self.assertEqual(len(detected), 1)

    def test_str_of_literal_float(self):
        detected = self.get_detected_nodes('str_of_literal_float.py')
        self.assertEqual(len(detected), 1)

    def test_str_of_literal_int(self):
        detected = self.get_detected_nodes('str_of_literal_int.py')
        self.assertEqual(len(detected), 1)

    def test_str_of_mixed_output(self):
        detected = self.get_detected_nodes('str_of_mixed_output.py')
        self.assertEqual(len(detected), 1)


# Todo: change the asserts number and mutated code
