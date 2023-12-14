import ast
import pathlib

from mutation_testing.detection import PatternDetector
from mutation_testing.running_test_cases import UnittestRunner, PytestRunner
from mutation_testing.mutator import mutate_source_tree
from mutation_testing.utils import revert_source_file, copy_source_file, \
    change_source_file, MutationLogger, get_python_files
from mutation_testing.dyn_run import run_instrumentation, run_analysis, restore_original_files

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
        if self.exclude_directories is None:
            self.exclude_directories = []
        self.exclude_directories.append(TEST_SCRIPT_FILE)
        self.logger = MutationLogger()

    def run_dynamic_only(self):
        python_files = get_python_files(self.root_directory, self.exclude_directories)
        self.run_dynapyt(python_files)
        patterns = PatternDetector.get_dynamic_patterns()
        patterns_per_file = self.get_patterns_per_file(patterns)
        for source_code_path in patterns_per_file.keys():
            self.run_for_current_file(patterns_per_file[source_code_path], source_code_path)

    @staticmethod
    def get_patterns_per_file(patterns):
        patterns_per_file = {}
        for pattern in patterns:
            if pattern.pattern_location.filename not in patterns_per_file.keys():
                patterns_per_file[pattern.pattern_location.filename] = []
            patterns_per_file[pattern.pattern_location.filename].append(pattern)
        return patterns_per_file

    def run_for_current_file(self, patterns, source_code_path):
        current_source_code_ast = self.__initialize_source_code(source_code_path)
        for pattern in patterns:
            self.mutate_for_current_pattern(current_source_code_ast, pattern, source_code_path)

    def mutate_for_current_pattern(self, current_source_code_ast, pattern, source_code_path):
        copy_source_file(source_code_path)
        change_source_file(source_code_path, self.mutate_code(pattern, current_source_code_ast))
        test_result = self.get_test_result()
        revert_source_file(source_code_path)
        self.log_results(pattern, source_code_path, test_result)

    def log_results(self, pattern, source_code_path, test_result):
        ratio_result, failed_tests_result = None, None
        if test_result:
            ratio_result = test_result[0]
            failed_tests_result = test_result[1]
        self.logger.write_to_csv(
            [pattern.operator.get_operator_name(), pattern.pattern_location.start_line, source_code_path,
             ratio_result, failed_tests_result])

    def do_pattern_detection(self):
        python_files = get_python_files(self.root_directory, self.exclude_directories)
        self.run_dynapyt(python_files)
        return PatternDetector.get_dynamic_patterns()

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
    def mutate_code(pattern, current_source_code_ast):
        mutated_tree = mutate_source_tree(
            pattern.node, pattern.operator.mutate(pattern.node), current_source_code_ast)
        return ast.unparse(mutated_tree)

    def get_test_result(self):
        test_runner = self.get_test_runner()
        self.__initialize_test_runner(test_runner)
        test_runner.run_tests(self.root_directory)
        return test_runner.get_result()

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
        restore_original_files(self.root_directory, self.exclude_directories, [TEST_SCRIPT_FILE])


ONE_FILE_TEST_SCRIPT_TEMPLATE = 'one_file_test_script_template.tmp'


class MutationTestingVerifier:
    def __init__(self, source_code_path, test_file_path):
        self.source_code_path = source_code_path
        self.test_file_path = test_file_path

    def run(self):
        self.run_dynapyt(self.source_code_path, self.test_file_path)
        patterns = PatternDetector.get_dynamic_patterns()
        print("Found patterns: ", patterns)
        self.run_mutation_testing(patterns, self.source_code_path)

    def run_dynapyt(self, source_code_path, test_file_path):
        run_instrumentation([source_code_path])
        self.generate_code_script(test_file_path)
        run_analysis(test_file_path)
        restore_original_files(".", [TEST_SCRIPT_FILE], [TEST_SCRIPT_FILE])

    def run_mutation_testing(self, patterns, source_code_path):
        current_source_code_ast = self.__initialize_source_code(source_code_path)
        for pattern in patterns:
            self.mutate_for_current_pattern(current_source_code_ast, pattern, source_code_path)

    def mutate_for_current_pattern(self, current_source_code_ast, pattern, source_code_path):
        copy_source_file(source_code_path)
        change_source_file(source_code_path, self.mutate_code(pattern, current_source_code_ast))
        test_result = self.get_test_result()
        revert_source_file(source_code_path)
        self.log_results(pattern, source_code_path, test_result)

    @staticmethod
    def log_results(pattern, source_code_path, test_result):
        print("Pattern: " + pattern.operator.get_operator_name())
        print("Line: " + str(pattern.pattern_location.start_line))
        print("Source code path: " + source_code_path)
        print("Test Results " + str(test_result))

    @staticmethod
    def generate_code_script(test_file_path):
        current_path = str(pathlib.Path(__file__).parent.resolve())
        with open(current_path + "/" + ONE_FILE_TEST_SCRIPT_TEMPLATE, 'r') as f:
            template = f.read()
        script = template.format(test_file_path=test_file_path)
        with open(TEST_SCRIPT_FILE, 'w') as f:
            f.write(script)

    @staticmethod
    def mutate_code(pattern, current_source_code_ast):
        mutated_tree = mutate_source_tree(
            pattern.node, pattern.operator.mutate(pattern.node), current_source_code_ast)
        return ast.unparse(mutated_tree)

    def get_test_result(self):
        test_runner = UnittestRunner()
        self.__initialize_test_runner(test_runner)
        test_runner.run_tests()
        return test_runner.get_result()

    def __initialize_test_runner(self, test_runner):
        test_runner.create_test_suite(is_module=True, test_module_path=self.test_file_path)

    @staticmethod
    def __initialize_source_code(source_code_path: str):
        current_source_code = open(source_code_path, 'r').read()
        return ast.parse(current_source_code)
