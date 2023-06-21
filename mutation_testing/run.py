from mutation import MutationTesting


test_code_file = \
    'mutation_testing/tests/sample_codes/missing_conversion_to_list_samples/test/test_literal_list_map_sample.py'

source_code_file = \
    'mutation_testing/tests/sample_codes/missing_conversion_to_list_samples/code/literal_list_map_sample.py'


mutation_testing = MutationTesting(source_code_file, test_code_file)
mutation_testing.run()
