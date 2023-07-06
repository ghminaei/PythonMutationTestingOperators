from unittest.result import TestResult
from unittest.loader import TestLoader
from unittest.suite import TestSuite

from .utils import get_module_from_path


class UnittestRunner:

    def __init__(self):
        self._initialize()

    def _initialize(self):
        self.test_suite = TestSuite()
        self.test_result = TestResult()
        self.test_loader = TestLoader()

    def create_test_suite(self, test_paths, test_file_pattern='test_*.py'):
        self._initialize()
        test_directories = test_paths.get('directories', [])
        test_files = test_paths.get('files', [])
        if test_files is None:
            test_files = []
        if test_directories is None:
            test_directories = []

        self._add_tests_from_directories(test_directories, test_file_pattern)
        self._add_tests_from_files(test_files)

    def run_tests(self):
        self.test_suite.run(self.test_result)

    def _add_tests_from_files(self, test_files):
        for test_file in test_files:
            module = self.test_loader.loadTestsFromName(test_file)
            self.test_suite.addTests(module)

    def _add_tests_from_directories(self, test_directories, test_file_pattern='test_*.py'):
        for test_dir in test_directories:
            self.test_suite.addTests(self.test_loader.discover(test_dir, pattern=test_file_pattern))

    def get_result(self):
        # for now, it returns the ratio of passed/all test cases and a list of failed test cases
        all_tests_count = self.test_result.testsRun
        passed_tests_count = all_tests_count - len(self.test_result.failures) - len(self.test_result.errors)
        failed_tests = self.test_result.failures + self.test_result.errors
        ration_of_passed_tests = passed_tests_count / all_tests_count
        return ration_of_passed_tests, failed_tests
