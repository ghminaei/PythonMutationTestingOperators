import argparse
from os import walk

from mutation_testing.mutation import MutationTesting


def main():
    parser = argparse.ArgumentParser(description="Python Project Test Runner")
    parser.add_argument("-t", "--test-directories", nargs="+", help="Paths to the test directories")
    parser.add_argument("-f", "--test-files", nargs="+", help="Paths to the test files")
    parser.add_argument("-r", "--root-directory", required=True, help="Root directory of the Python project")
    parser.add_argument("-p", "--test-pattern", default="test*.py", help="Pattern for test file names (default: "
                                                                         "test*.py)")
    parser.add_argument("-s", "--test-script-file", help="Path to the test script file")
    parser.add_argument("-x", "--exclude-directories", nargs="+", help="Paths to the directories to be excluded")
    parser.add_argument("-m", "--test-runner", default="unittest", help="Choose between pytest and unittest")

    args = parser.parse_args()

    if args.test_script_file:
        if args.test_directories or args.test_files:
            parser.error("When providing a test script file, do not specify test directories or test files.")

    run_mutation_testing(
        args.test_directories, args.test_files, args.root_directory,
        args.test_pattern, args.test_script_file, args.exclude_directories, args.test_runner
    )


def get_all_file_names_in_dir(dir_path):
    file_names = []
    for (dir_root, dir_names, filenames) in walk(dir_path):
        file_names.extend(filenames)
        break
    return file_names


def run_mutation_testing(
        test_directories,
        test_files, root_directory, test_file_pattern, test_script_file, exclude_directories, test_runner):
    if test_script_file:
        test_directories = []
        test_files = [test_script_file]
    elif test_directories is None:
        test_directories = []
    elif test_files is None:
        test_files = []

    # test_paths = {'directories': test_directories, 'files': test_files}
    mutation_testing = MutationTesting(
        root_directory=root_directory, exclude_directories=exclude_directories,
        test_script_file=test_script_file, test_runner=test_runner)
    mutation_testing.run()


if __name__ == '__main__':
    main()
