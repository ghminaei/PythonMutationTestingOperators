import os
import pytest

from .base_suite_runner import BaseSuiteRunner


class PytestRunner(BaseSuiteRunner):
    def _initialize(self):
        super()._initialize()

    def create_test_suite(
            self, project_root=None, test_file_pattern='test_*.py', is_module=False, test_module_path=None):
        pass

    def run_tests(self, project_root=None):
        pytest.main([project_root])

    def get_result(self):
        pass

    def calculate_coverage(self, project_root=None, test_file_pattern='test_*.py'):
        self.coverage.start()
        pytest.main([project_root])
        self.coverage.stop()
        self.coverage.save()
        self.coverage_data = self.coverage.get_data()

    def print_coverage_report(self):
        print("\nCoverage Report:")
        print(self.get_covered_lines())

    def get_covered_lines(self):
        covered_lines = {}
        for filename in self.coverage_data.measured_files():
            lines_covered = self.coverage_data.lines(os.path.abspath(filename))
            covered_lines[filename] = lines_covered
        return covered_lines
