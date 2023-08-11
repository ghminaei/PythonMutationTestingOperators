import ast
import os
import coverage

from mutation_testing.ast_extractor import ASTExtractor
from mutation_testing.mutation_operators import ALL_OPERATORS
from mutation_testing.detection import PatternDetector
from mutation_testing.running_test_cases import UnittestRunner, PytestRunner
from mutation_testing.mutator import mutate_source_tree
from mutation_testing.utils import revert_source_file, copy_source_file, \
    change_source_file, MutationLogger, get_python_files

DEFAULT_TEST_PATTERN = 'test_*.py'
UNITTEST = 'unittest'
PYTEST = 'pytest'


class MutationTesting:

    def __init__(
            self, root_directory, test_file_pattern=DEFAULT_TEST_PATTERN, exclude_directories=None, test_runner=UNITTEST):
        self.current_source_ast_tree = None
        self.current_source_code = None
        self.ast_extractor = ASTExtractor()
        self.pattern_detector = PatternDetector(ALL_OPERATORS)
        self.root_directory = root_directory
        self.test_file_pattern = test_file_pattern
        if test_runner == PYTEST:
            self.test_runner = PytestRunner()
        else:
            self.test_runner = UnittestRunner()
        self.exclude_directories = exclude_directories
        self.logger = MutationLogger()

    def __initialize_source_code(self, source_code_path):
        self.current_source_code = open(source_code_path, 'r').read()
        self.current_source_ast_tree = ast.parse(self.current_source_code)

    def __initialize_test_runner(self):
        self.test_runner.create_test_suite(self.root_directory, self.test_file_pattern)

    def detect_patterns(self):
        self.ast_extractor.visit(self.current_source_ast_tree)
        for node in self.ast_extractor.get_nodes():
            self.pattern_detector.detect(node)

    def mutate_code(self, pattern):
        mutated_tree = mutate_source_tree(
            pattern.node, pattern.operator.mutate(pattern.node), self.current_source_ast_tree)
        return ast.unparse(mutated_tree)

    def get_test_result(self):
        self.__initialize_test_runner()
        self.test_runner.run_tests(self.root_directory)
        return self.test_runner.get_result()

    def mutate_and_test(self, pattern, source_code_path):
        copy_source_file(source_code_path)
        change_source_file(source_code_path, self.mutate_code(pattern))
        revert_source_file(source_code_path)
        return self.get_test_result()

    def get_covered_lines(self):
        self.test_runner.calculate_coverage(self.root_directory, self.test_file_pattern)
        self.test_runner.print_coverage_report()
        return self.test_runner.get_covered_lines()

    # This is the main method that is called from the CLI
    def run(self):
        python_files = get_python_files(self.root_directory, self.exclude_directories)
        covered_lines_files = self.get_covered_lines()
        print("Covered lines files: ", covered_lines_files)
        for key, value in covered_lines_files.items():
            self.logger.write_to_txt("file: {}, covered: {}".format(key, value))
        for source_code_path in python_files:
            self.run_mutation_over_file(covered_lines_files, source_code_path)

    def run_mutation_over_file(self, covered_lines_files, source_code_path):
        self.__initialize_source_code(source_code_path)
        self.detect_patterns()
        for pattern in self.pattern_detector.get_patterns():
            covered_lines = covered_lines_files.get(os.path.abspath(source_code_path))
            self.log_based_on_coverage(covered_lines, pattern, source_code_path)

    def log_based_on_coverage(self, covered_lines, pattern, source_code_path):
        if not covered_lines:
            self.log_not_covered_file(pattern, source_code_path)
        elif pattern.line in covered_lines:
            self.run_covered_line(pattern, source_code_path)
        else:
            self.log_not_covered_line(pattern, source_code_path)

    def log_not_covered_line(self, pattern, source_code_path):
        self.logger.write_to_csv(
            [pattern.operator, pattern.line, source_code_path, 'Line Is Not Covered', 0,
             '-'])

    def log_not_covered_file(self, pattern, source_code_path):
        self.logger.write_to_csv(
            [pattern.operator, pattern.line, source_code_path, 'File Is not Covered', 0, '-'])

    def run_covered_line(self, pattern, source_code_path):
        test_result = self.mutate_and_test(pattern, source_code_path)
        ratio_result, failed_tests_result = None, None
        if test_result:
            ratio_result = test_result[0]
            failed_tests_result = test_result[1]
        self.logger.write_to_csv(
            [pattern.operator, pattern.line, source_code_path, 'Is Covered', ratio_result, failed_tests_result])

    # These "for one file" are not used in CLI and are accessible only from the run.py script
    def get_test_result_for_one_file(self, test_module_path):
        self.test_runner.create_test_suite(is_module=True, test_module_path=test_module_path)
        self.test_runner.run_tests()
        return self.test_runner.get_result()

    def get_coverage_for_one_file(self, test_module_path):
        cov = coverage.Coverage()
        cov.start()
        self.test_runner.create_test_suite(is_module=True, test_module_path=test_module_path)
        self.test_runner.run_tests()
        cov.stop()
        cov.save()
        return cov.get_data()

    def run_for_one_file(self, source_code_path, test_module_path, operator_name):
        self.__initialize_source_code(source_code_path)
        self.detect_patterns()
        for pattern in self.pattern_detector.get_patterns():
            print("pattern: ", pattern.operator)
            coverage_data = self.get_coverage_for_one_file(test_module_path)
            covered_lines = coverage_data.lines(os.path.abspath(source_code_path))
            print("coverage lines : ", covered_lines)
            if covered_lines is None:
                print("coverage is None")
                continue
            if pattern.line in covered_lines:
                print("line is covered")
                copy_source_file(source_code_path)
                change_source_file(source_code_path, self.mutate_code(pattern))
            else:
                print("line is not covered")
                continue
            test_result = self.get_test_result_for_one_file(test_module_path)
            print("results ratio : ", test_result[0])
            print("failed : ", test_result[1])
            revert_source_file(source_code_path)
            self.logger.write_to_csv(
                [operator_name, source_code_path.split('/')[-1], len(self.pattern_detector.get_patterns()) > 0,
                 test_result[0]])
        else:
            self.logger.write_to_csv(
                [operator_name, source_code_path.split('/')[-1], len(self.pattern_detector.get_patterns()) > 0, 0])
        print("Done!")
