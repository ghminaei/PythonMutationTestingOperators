import argparse
from os import walk

from mutation_testing.mutation import MutationTesting


def main():
    parser = argparse.ArgumentParser(description="Python Project Test Runner")
    parser.add_argument("-t", "--test-directories", nargs="+", help="Paths to the test directories")
    parser.add_argument("-f", "--test-files", nargs="+", help="Paths to the test files")
    parser.add_argument("-r", "--root-directory", required=True, help="Root directory of the Python project")
    parser.add_argument("-p", "--test-pattern", default="test*.py",
                        help="Pattern for test file names (default: test*.py)")

    args = parser.parse_args()

    if not args.test_directories and not args.test_files:
        parser.error("At least one test file or test directory must be provided.")

    run_mutation_testing(args.test_directories, args.test_files, args.root_directory, args.test_pattern)


def get_all_file_names_in_dir(dir_path):
    file_names = []
    for (dir_root, dir_names, filenames) in walk(dir_path):
        file_names.extend(filenames)
        break
    return file_names


def run_mutation_testing(test_directories, test_files, root_directory, test_file_pattern):
    if test_directories is None:
        test_directories = []
    if test_files is None:
        test_files = []
    test_paths = {'directories': test_directories, 'files': test_files}
    mutation_testing = MutationTesting(root_directory, test_paths, test_file_pattern)
    mutation_testing.run()


if __name__ == '__main__':
    main()
