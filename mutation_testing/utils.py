import os
import csv
import fnmatch
import json
import glob

from mutation_testing.constants import DYNAMIC_PATTERN_FILENAME


def change_source_file(source_file, new_code):
    with open(source_file, 'w') as f:
        f.write(new_code)


def revert_source_file(source_file):
    import os

    target = source_file + '.bak'

    os.remove(source_file)
    os.rename(target, source_file)


def copy_source_file(source_file):
    import shutil

    original = source_file
    target = source_file + '.bak'

    shutil.copyfile(original, target)


DEFAULT_FIELDNAMES = ['operator', 'source_code_path', 'source_code_line', 'mutant_result', 'before_lines', 'after_lines',
                      'duration']


class MutationLogger:
    def __init__(self,
                 scv_filename='csv_results.csv',
                 txt_filename='txt_results.txt',
                 fieldnames=None):
        if fieldnames is None:
            fieldnames = DEFAULT_FIELDNAMES
        if os.path.exists(scv_filename):
            os.remove(scv_filename)
        with open(scv_filename, 'w') as f:
            writer = csv.writer(f)
            writer.writerow(fieldnames)

        self.csv_filename = scv_filename

        self.txt_filename = txt_filename
        if os.path.exists(self.txt_filename):
            os.remove(self.txt_filename)
        with open(self.txt_filename, 'w') as f:
            f.write('')

    def write_to_csv(self, data):
        with open(self.csv_filename, 'a') as f:
            writer = csv.writer(f)
            writer.writerow(data)

    def write_to_txt(self, data):
        with open(self.txt_filename, 'a') as f:
            f.write(data)
            f.write('\n')


def get_python_files(root_directory, exclude_directories=None, include_directories=None, exclude_patterns=None):
    """
    Get a list of Python files within a specified root directory, with options to exclude directories,
    include specific directories, and exclude files based on patterns.

    :param root_directory: The root directory to start searching for Python files.
    :param exclude_directories: A list of directories to exclude from the search.
    :param include_directories: A list of directories to include in the search (if provided).
    :param exclude_patterns: A list of file patterns to exclude from the result.
    :return: A list of paths to Python files that meet the specified criteria.
    """
    if exclude_directories is None:
        exclude_directories = []
    if include_directories is None:
        include_directories = []
    if exclude_patterns is None:
        exclude_patterns = []

    python_files = []
    abs_exclude_directories = [os.path.join(root_directory, ex_dir) for ex_dir in exclude_directories]
    abs_include_directories = [os.path.join(root_directory, inc_dir) for inc_dir in include_directories]

    if include_directories:
        start_dirs = abs_include_directories
    else:
        start_dirs = [root_directory]

    for start_dir in start_dirs:
        for path, sub_dirs, files in os.walk(start_dir):
            if not any([path.startswith(j) for j in abs_exclude_directories]):
                for name in files:
                    if name.endswith('.py'):
                        file_path = os.path.join(path, name)

                        if not any(fnmatch.fnmatch(file_path, pattern) for pattern in exclude_patterns):
                            python_files.append(file_path)

    return python_files


def hashable_pattern_location(location):
    return (
        location['filename'],
        location['short_filename'],
        location['start_line'],
        location['start_col'],
        location['end_line'],
        location['end_col'],
        location['node_name']
    )


def hashable_pattern_data(data):
    key = []
    if 'dynamic_data' in data and data['dynamic_data'] is not None:
        for k, v in data['dynamic_data'].items():
            key.append(str(str(k) + str(v)))

    if 'static_data' in data and data['static_data'] is not None:
        for k, v in data['static_data'].items():
            key.append(str(str(k) + str(v)))

    return ','.join(key)


def create_key(entry):
    operator_name = entry['operator_name']
    if operator_name == 'DeleteFunctionArgument':
        return (
            entry['operator_name'],
            entry['pattern_status'],
            hashable_pattern_location(entry['pattern_location'], ),
            hashable_pattern_data(entry['pattern_data'])
        )
    return (
        entry['operator_name'],
        entry['pattern_status'],
        hashable_pattern_location(entry['pattern_location'], ),
    )


def merge_dynamic_results(
        output_file=DYNAMIC_PATTERN_FILENAME,
        general_input_name=DYNAMIC_PATTERN_FILENAME,
        glob_pattern='gw*'
):
    input_files = glob.glob(f"{glob_pattern}_{general_input_name}")

    if not input_files:
        print(f"No files found matching pattern '{glob_pattern}_{general_input_name}'")
        return
    combined_entries = []
    seen_entries = set()
    for file in input_files:
        with open(file, 'r') as f:
            data = json.load(f)
            for entry in data:
                key = create_key(entry)
                if key not in seen_entries:
                    seen_entries.add(key)
                    combined_entries.append(entry)

    with open(output_file, 'w') as f:
        json.dump(combined_entries, f, indent=4)

    print(f"Combined JSON written to {output_file}")


def determine_mutant_result(test_result):
    last_line = get_last_line(test_result)
    test_parts = extract_test_parts(last_line)
    status = result_status(last_line, test_parts)
    return status


def get_last_line(value):
    if isinstance(value, bytes):
        value = value.decode('utf-8')  # Convert bytes to string

    if value in ['', 'TIMEOUT']:
        return value

    value = value.strip()

    all_val_parts = []
    value = value.split('\\n')
    for v in value:
        all_val_parts.extend(v.split('\n'))

    if len(all_val_parts) < 2:
        return ''

    if '=' in all_val_parts[-1]:
        last_line = all_val_parts[-1].replace('=', '').strip()
    else:
        last_line = all_val_parts[-2].replace('=', '').strip()
    return last_line


def extract_test_parts(text):
    if isinstance(text, bytes):
        text = text.decode('utf-8')  # Convert bytes to string

    if text != '' and text != 'TIMEOUT':
        count_time = text.split('in')
        time = count_time[-1].strip()
        counts = count_time[0].split(',')
        counts = [count.strip() for count in counts]
        count_dict = {}
        for count in counts:
            count = count.split(' ')
            if count[0].isnumeric():
                count_dict[str('test_' + count[-1])] = int(count[0])
        count_dict['test_time'] = time
        return count_dict
    return {}


def result_status(last_line_value, test_parts_values):
    if last_line_value == 'TIMEOUT':
        return 'TIMEOUT'
    if last_line_value == '':
        return 'DEAD'
    try:
        if test_parts_values.get('test_failed', 0) > 0 or test_parts_values.get('test_errors',
                                                                                0) > 0 or test_parts_values.get(
                'test_error', 0) > 0:
            return 'DEAD'
    except KeyError:
        return 'ALIVE'
    return 'ALIVE'
