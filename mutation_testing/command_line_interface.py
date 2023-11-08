import argparse
from os import walk

from mutation_testing.mutation import MutationTesting


def main():
    parser = argparse.ArgumentParser(description="Python Project Test Runner")
    parser.add_argument("-r", "--root-directory", required=True, help="Root directory of the Python project")
    parser.add_argument("-x", "--exclude-directories", nargs="+", help="Paths to the directories to be excluded")
    parser.add_argument("-m", "--test-runner", default="unittest", help="Choose between pytest and unittest")
    parser.add_argument("-d", "--dynamic", help="Run dynamic analysis", action="store_true")

    args = parser.parse_args()

    if args.dynamic:
        run_dynamic_mutation_testing(args.root_directory, args.exclude_directories)
    else:
        run_mutation_testing(args.root_directory, args.exclude_directories, args.test_runner)


def get_all_file_names_in_dir(dir_path):
    file_names = []
    for (dir_root, dir_names, filenames) in walk(dir_path):
        file_names.extend(filenames)
        break
    return file_names


def run_mutation_testing(root_directory, exclude_directories, test_runner):
    mutation_testing = MutationTesting(
        root_directory=root_directory, exclude_directories=exclude_directories, test_runner=test_runner)
    mutation_testing.run()


def run_dynamic_mutation_testing(root_directory, exclude_directories):
    mutation_testing = MutationTesting(
        root_directory=root_directory, exclude_directories=exclude_directories)
    mutation_testing.run_dynapyt()


if __name__ == '__main__':
    main()
