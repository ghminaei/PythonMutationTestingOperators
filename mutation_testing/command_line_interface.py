import argparse
from os import walk

from mutation_testing.mutation import MutationTesting


def main():
    parser = argparse.ArgumentParser(description="Python Project Test Runner")
    parser.add_argument("-r", "--root-directory", required=True, help="Root directory of the Python project")
    parser.add_argument("-x", "--exclude-directories", nargs="+", help="Paths to the directories to be excluded")
    parser.add_argument("-m", "--test-runner", default="unittest", help="Choose between pytest and unittest")
    parser.add_argument("-i", "--include-directories", nargs="+", help="Paths to the directories to be included")
    parser.add_argument("-p", "--exclude-patterns", nargs="+", help="Patterns to exclude from the result")

    args = parser.parse_args()
    run_mutation_testing(
        root_directory=args.root_directory,
        exclude_directories=args.exclude_directories,
        test_runner=args.test_runner,
        include_directories=args.include_directories,
        exclude_patterns=args.exclude_patterns)


def get_all_file_names_in_dir(dir_path):
    file_names = []
    for (dir_root, dir_names, filenames) in walk(dir_path):
        file_names.extend(filenames)
        break
    return file_names


def run_mutation_testing(root_directory, exclude_directories, test_runner, include_directories, exclude_patterns):
    mutation_testing = MutationTesting(
        root_directory=root_directory,
        exclude_directories=exclude_directories,
        include_directories=include_directories,
        exclude_patterns=exclude_patterns,
        test_runner=test_runner)
    mutation_testing.run()


if __name__ == '__main__':
    main()
