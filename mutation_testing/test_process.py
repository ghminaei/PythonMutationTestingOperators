import sys

from mutation_testing.running_test_cases import UnittestRunner, PytestRunner
from mutation_testing.constants import PYTEST


def get_test_runner(test_runner_name):
    if test_runner_name == PYTEST:
        return PytestRunner()
    else:
        return UnittestRunner()


def get_test_result(test_runner_name, test_root=None, test_file_pattern=None, is_module=False, test_module_path=None):
    test_runner = get_test_runner(test_runner_name)
    if is_module:
        test_runner.create_test_suite(is_module=True, test_module_path=test_module_path)
    else:
        test_runner.create_test_suite(test_root, test_file_pattern)
    test_runner.run_tests(test_root)
    return test_runner.get_result(test_root)


if __name__ == '__main__':
    args = sys.argv
    if len(args) < 2:
        print("Please provide the test runner name")
        sys.exit(1)
    # args are test_runner_name, test_root, test_file_pattern
    # or
    # args are test_runner_name, is_module, test_module_path
    test_runner_name = args[1]
    if args[2] == 'True':
        is_module = True
        test_module_path = args[3]
        test_root = None
        test_file_pattern = None
    else:
        is_module = False
        test_module_path = None
        test_root = args[2]
        test_file_pattern = args[3]
    result = get_test_result(test_runner_name, test_root, test_file_pattern, is_module, test_module_path)
    passed_count = str(result.get("passed_count", None))
    failed_count = str(result.get("failed_count", None))
    skipped_count = str(result.get("skipped_count", None))
    failed_names = result.get("failed_names", None)
    if failed_names:
        failed_names = "**".join(failed_names)
    else:
        failed_names = ""
    return_string = passed_count + "&&" + failed_count + "&&" + skipped_count + "&&" + failed_names
    # return the result to caller of this subprocess
    print(return_string)


