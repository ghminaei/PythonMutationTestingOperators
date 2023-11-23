import ast
import os
import coverage
import pathlib

from mutation_testing.ast_extractor import ASTExtractor
from mutation_testing.mutation_operators import ALL_OPERATORS
from mutation_testing.detection import PatternDetector
from mutation_testing.running_test_cases import UnittestRunner, PytestRunner
from mutation_testing.mutator import mutate_source_tree
from mutation_testing.utils import revert_source_file, copy_source_file, \
    change_source_file, MutationLogger, get_python_files
from mutation_testing.dyn_run import run_instrumentation, run_analysis, restore_original_files

EQUIVALENT_PATTERNS_FILE = "equivalent_patterns.txt"
TEST_SCRIPT_TEMPLATE = "dyn_test_script_template.tmp"
TEST_SCRIPT_FILE = "dyn_test_script.py"

DEFAULT_TEST_PATTERN = 'test_*.py'
UNITTEST = 'unittest'
PYTEST = 'pytest'


class MutationTesting:

    def __init__(
            self, root_directory=None, test_file_pattern=DEFAULT_TEST_PATTERN, exclude_directories=None,
            test_runner=UNITTEST):
        self.root_directory = root_directory
        self.test_file_pattern = test_file_pattern
        self.test_runner = test_runner
        self.exclude_directories = exclude_directories
        self.logger = MutationLogger()

    @staticmethod
    def __initialize_source_code(source_code_path: str):
        current_source_code = open(source_code_path, 'r').read()
        return ast.parse(current_source_code)

    def get_test_runner(self):
        if self.test_runner == PYTEST:
            return PytestRunner()
        else:
            return UnittestRunner()

    def __initialize_test_runner(self, test_runner):
        test_runner.create_test_suite(self.root_directory, self.test_file_pattern)

    @staticmethod
    def detect_patterns(current_source_ast_tree, current_source_code_path=None):
        ast_extractor = ASTExtractor()
        pattern_detector = PatternDetector(ALL_OPERATORS)
        ast_extractor.visit(current_source_ast_tree)
        for node in ast_extractor.get_nodes():
            pattern_detector.detect(node, current_source_code_path)
        return pattern_detector

    @staticmethod
    def mutate_code(pattern, current_source_code_ast):
        mutated_tree = mutate_source_tree(
            pattern.node, pattern.operator.mutate(pattern.node), current_source_code_ast)
        return ast.unparse(mutated_tree)

    def get_test_result(self):
        test_runner = self.get_test_runner()
        self.__initialize_test_runner(test_runner)
        test_runner.run_tests(self.root_directory)
        return test_runner.get_result()

    def mutate_and_test(self, pattern, source_code_path, current_source_code_ast):
        copy_source_file(source_code_path)
        change_source_file(source_code_path, self.mutate_code(pattern, current_source_code_ast))
        revert_source_file(source_code_path)
        return self.get_test_result()

    def get_covered_lines(self):
        test_runner = self.get_test_runner()
        test_runner.calculate_coverage(self.root_directory, self.test_file_pattern)
        test_runner.print_coverage_report()
        return test_runner.get_covered_lines()

    # This is the main method that is called from the CLI
    def generate_test_script(self):
        current_path = str(pathlib.Path(__file__).parent.resolve())
        with open(current_path + "/" + TEST_SCRIPT_TEMPLATE, 'r') as f:
            template = f.read()
        script = template.format(
            test_runner_type=self.test_runner,
            root_directory=self.root_directory,
            test_file_pattern=self.test_file_pattern
        )

        with open(TEST_SCRIPT_FILE, 'w') as f:
            f.write(script)

    def run_dynapyt(self, python_files):
        run_instrumentation(python_files)
        self.generate_test_script()
        run_analysis(TEST_SCRIPT_FILE)
        restore_original_files(self.root_directory, self.exclude_directories, ["dyn_test_script.py"])

    def run(self):
        python_files = get_python_files(self.root_directory, self.exclude_directories)
        self.run_dynapyt(python_files)
        covered_lines_files = self.get_covered_lines()
        print("Covered lines files: ", covered_lines_files)
        for key, value in covered_lines_files.items():
            self.logger.write_to_txt("file: {}, covered: {}".format(key, value))
        for source_code_path in python_files:
            self.run_mutation_over_file(covered_lines_files, source_code_path)

    def run_mutation_over_file(self, covered_lines_files, source_code_path):
        current_source_code_ast = self.__initialize_source_code(source_code_path)
        pattern_detector = self.detect_patterns(current_source_code_ast, source_code_path)
        for pattern in pattern_detector.get_patterns():
            covered_lines = covered_lines_files.get(os.path.abspath(source_code_path))
            self.log_based_on_coverage(covered_lines, pattern, source_code_path, current_source_code_ast)
        self.log_equivalent_patterns(source_code_path, pattern_detector.get_equivalent_patterns())

    @staticmethod
    def log_equivalent_patterns(source_code_path, equivalent_patterns):
        if not equivalent_patterns:
            return
        with open(EQUIVALENT_PATTERNS_FILE, 'w') as file:
            file.write("File: {}\n".format(source_code_path))
            for pattern in equivalent_patterns:
                print("pattern: ", pattern.serialize_to_json())
                file.write(pattern.serialize_to_json() + "\n")

    def log_based_on_coverage(self, covered_lines, pattern, source_code_path, current_source_code_ast):
        if not covered_lines:
            self.log_not_covered_file(pattern, source_code_path)
        elif pattern.pattern_location.start_line in covered_lines:
            self.run_covered_line(pattern, source_code_path, current_source_code_ast)
        else:
            self.log_not_covered_line(pattern, source_code_path)

    def log_not_covered_line(self, pattern, source_code_path):
        self.logger.write_to_csv(
            [pattern.operator, pattern.pattern_location.start_line, source_code_path, 'Line Is Not Covered', 0,
             '-'])

    def log_not_covered_file(self, pattern, source_code_path):
        self.logger.write_to_csv(
            [pattern.operator, pattern.pattern_location.start_line, source_code_path, 'File Is not Covered', 0, '-'])

    def run_covered_line(self, pattern, source_code_path, current_source_code_ast):
        test_result = self.mutate_and_test(pattern, source_code_path, current_source_code_ast)
        ratio_result, failed_tests_result = None, None
        if test_result:
            ratio_result = test_result[0]
            failed_tests_result = test_result[1]
        self.logger.write_to_csv(
            [pattern.operator, pattern.pattern_location.start_line, source_code_path, 'Is Covered', ratio_result, failed_tests_result])

    # These "for one file" are not used in CLI and are accessible only from the run.py script
    def get_test_result_for_one_file(self, test_module_path):
        test_runner = self.get_test_runner()
        test_runner.create_test_suite(is_module=True, test_module_path=test_module_path)
        test_runner.run_tests()
        return test_runner.get_result()

    def get_coverage_for_one_file(self, test_module_path):
        test_runner = self.get_test_runner()
        cov = coverage.Coverage()
        cov.start()
        test_runner.create_test_suite(is_module=True, test_module_path=test_module_path)
        test_runner.run_tests()
        cov.stop()
        cov.save()
        return cov.get_data()

    def run_for_one_file(self, source_code_path, test_module_path, operator_name):
        current_source_code_ast = self.__initialize_source_code(source_code_path)
        pattern_detector = self.detect_patterns(current_source_code_ast, source_code_path)
        for pattern in pattern_detector.get_patterns():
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
                change_source_file(source_code_path, self.mutate_code(pattern, current_source_code_ast))
            else:
                print("line is not covered")
                continue
            test_result = self.get_test_result_for_one_file(test_module_path)
            print("results ratio : ", test_result[0])
            print("failed : ", test_result[1])
            revert_source_file(source_code_path)
            self.logger.write_to_csv(
                [operator_name, source_code_path.split('/')[-1], len(pattern_detector.get_patterns()) > 0,
                 test_result[0]])
        else:
            self.logger.write_to_csv(
                [operator_name, source_code_path.split('/')[-1], len(pattern_detector.get_patterns()) > 0, 0])
        print("Done!")
