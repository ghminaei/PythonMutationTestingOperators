from mutation import MutationTesting


test_code_file = \
    'mutation_testing/tests/sample_codes/missing_conversion_to_list_samples/test/test_list_of_constants_sample.py'

source_code_file = \
    'mutation_testing/tests/sample_codes/missing_conversion_to_list_samples/code/list_of_constants_sample.py'

source_code = open(source_code_file, 'r').read()

mutation_testing = MutationTesting(source_code)
mutation_testing.run()
