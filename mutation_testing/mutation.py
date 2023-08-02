import ast
import os
import coverage

from mutation_testing.ast_extractor import ASTExtractor
from mutation_testing.mutation_operators import ALL_OPERATORS
from mutation_testing.detection import PatternDetector
from mutation_testing.running_test_cases import UnittestRunner
from mutation_testing.mutator import mutate_source_tree
from mutation_testing.utils import revert_source_file, copy_source_file, change_source_file, write_to_csv


def get_python_files(root_directory, exclude_directories):
    if exclude_directories is None:
        exclude_directories = []
    python_files = []
    abs_exclude_directories = []
    for ex_dir in exclude_directories:
        abs_exclude_directories.append(os.path.join(root_directory, ex_dir))

    for path, sub_dirs, files in os.walk(root_directory):
        if not any([path.startswith(i) for i in abs_exclude_directories]):
            for name in files:
                if name.endswith('.py'):
                    python_files.append(os.path.join(path, name))
    return python_files


class MutationTesting:

    def __init__(self, root_directory, test_paths=None, test_file_pattern='test_*.py', test_script_file=None,
                 exclude_directories=None):
        self.test_script_file = test_script_file
        self.current_source_ast_tree = None
        self.current_source_code = None
        self.ast_extractor = ASTExtractor()
        self.pattern_detector = PatternDetector(ALL_OPERATORS)
        self.root_directory = root_directory
        self.test_paths = test_paths
        self.test_file_pattern = test_file_pattern
        self.test_runner = UnittestRunner()
        self.exclude_directories = exclude_directories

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
        self.test_runner.run_tests()
        return self.test_runner.get_result()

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

    def get_covered_lines(self):
        self.test_runner.calculate_coverage(self.root_directory, self.test_file_pattern)
        self.test_runner.print_coverage_report()
        return self.test_runner.get_covered_lines()

    def run(self):
        python_files = get_python_files(self.root_directory, self.exclude_directories)
        # print(python_files)
        covered_lines_files = self.get_covered_lines()
        for key, value in covered_lines_files.items():
            print("file: {}, covered: {}".format(key, value))

        for source_code_path in python_files:
            print("********************************************************************************")
            print("source code path: ", source_code_path)
            self.__initialize_source_code(source_code_path)
            self.detect_patterns()
            print(self.pattern_detector.get_patterns())
            for pattern in self.pattern_detector.get_patterns():
                print("**********************************")
                print("pattern {} at {}".format(pattern.operator, pattern.line))
                covered_lines = covered_lines_files.get(os.path.abspath(source_code_path))
                print("coverage lines : ", covered_lines)
                print('pattern line: ', pattern.line)
                if not covered_lines:
                    print("coverage is None")
                elif pattern.line in covered_lines:
                    print("line is covered")
                    self.mutate_and_test(pattern, source_code_path)
                else:
                    print("line is not covered")

                print("\n\n\n")

    def mutate_and_test(self, pattern, source_code_path):
        copy_source_file(source_code_path)
        change_source_file(source_code_path, self.mutate_code(pattern))
        if self.test_script_file:
            os.system(f'python {self.test_script_file}')
        else:
            print(self.get_test_result())
        revert_source_file(source_code_path)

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
            write_to_csv(
                [operator_name, source_code_path.split('/')[-1], len(self.pattern_detector.get_patterns()) > 0, test_result[0]])
        else:
            write_to_csv(
                [operator_name, source_code_path.split('/')[-1], len(self.pattern_detector.get_patterns()) > 0, 0])
        print("Done!")
