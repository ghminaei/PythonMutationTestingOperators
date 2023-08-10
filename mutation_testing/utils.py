import os
import csv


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


def init_csv(filename='op_results.csv'):
    fieldnames = ['operator', 'source_code_path', 'is_detected', 'results_ratio']
    if os.path.exists(filename):
        os.remove(filename)
    with open(filename, 'w') as f:
        writer = csv.writer(f)
        writer.writerow(fieldnames)


def write_to_csv(data, filename='op_results.csv'):
    with open(filename, 'a') as f:
        writer = csv.writer(f)
        writer.writerow(data)


class MutationLogger:
    def __init__(self, scv_filename='csv_results.csv', txt_filename='txt_results.txt'):
        fieldnames = ['operator', 'source_code_path', 'is_detected', 'results_ratio']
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


def get_python_files(root_directory, exclude_directories):
    if exclude_directories is None:
        exclude_directories = []
    python_files = []
    abs_exclude_directories = []
    for ex_dir in exclude_directories:
        abs_exclude_directories.append(os.path.join(root_directory, ex_dir))

    for path, sub_dirs, files in os.walk(root_directory):
        if not any([path.startswith(i) for i in abs_exclude_directories]):
            for name in files:
                if name.endswith('.py'):
                    python_files.append(os.path.join(path, name))
    return python_files