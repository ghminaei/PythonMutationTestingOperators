from unittest.result import TestResult
from unittest.loader import TestLoader

from .utils import get_module_from_path


class UnittestRunner:

    def __init__(self):
        self.test_suite = None
        self.test_result = TestResult()

    def create_test_suite(self, test_module_path):
        self._create_test_suite_from_module(get_module_from_path(test_module_path))

    def run_tests(self):
        self.test_suite.run(self.test_result)

    def _create_test_suite_from_module(self, test_module):
        test_loader = TestLoader()
        self.test_suite = test_loader.loadTestsFromModule(test_module)

    def get_result(self):
        # for now, it returns the ratio of passed/all test cases and a list of failed test cases
        all_tests_count = self.test_result.testsRun
        passed_tests_count = all_tests_count - len(self.test_result.failures) - len(self.test_result.errors)
        failed_tests = self.test_result.failures + self.test_result.errors
        ration_of_passed_tests = passed_tests_count / all_tests_count
        return ration_of_passed_tests, failed_tests
