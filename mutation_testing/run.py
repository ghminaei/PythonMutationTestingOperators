from os import walk
from mutation import MutationTesting


def get_all_file_names_in_dir(dir_path):
    file_names = []
    for (dir_root, dir_names, filenames) in walk(dir_path):
        file_names.extend(filenames)
        break
    return file_names


base_dir = 'mutation_testing/tests/sample_codes'
operator_name_sample = '/missing_conversion_immutable_datatypes_samples'
sample_code_dir = base_dir + operator_name_sample
sample_file_names = get_all_file_names_in_dir(sample_code_dir + '/code')
test_file_names = get_all_file_names_in_dir(sample_code_dir + '/test')

for sample_file in sample_file_names:
    print('Sample file: ', sample_file)
    test_code_file = sample_code_dir + '/test/' + 'test_' + sample_file
    source_code_file = sample_code_dir + '/code/' + sample_file
    mutation_testing = MutationTesting(root_directory=sample_code_dir)
    mutation_testing.run_for_one_file(source_code_file, test_code_file)
