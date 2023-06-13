from .base_operator_test import BaseOperatorTest
from mutation_testing.mutation_operators import MissingConversionImmutableDatatypes


class TestConversionImmutableDatatypes(BaseOperatorTest):
    def setUp(self):
        super().setUp()
        self.build_sample_path('missing_conversion_immutable_datatypes_samples')
        self.set_mutation_operator(MissingConversionImmutableDatatypes())

    def test_str_of_literal_int(self):
        detected = self.get_detected_nodes('str_of_literal_int.py')
        self.assertEqual(len(detected), 1)
