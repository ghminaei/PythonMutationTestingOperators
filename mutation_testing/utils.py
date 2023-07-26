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
