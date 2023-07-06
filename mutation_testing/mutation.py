import ast
import os

from mutation_testing.ast_extractor import ASTExtractor
from mutation_testing.mutation_operators import ALL_OPERATORS
from mutation_testing.detection import PatternDetector
from mutation_testing.running_test_cases import UnittestRunner
from mutation_testing.mutator import mutate_source_tree
from mutation_testing.utils import revert_source_file, copy_source_file, change_source_file


def get_python_files(root_directory, exclude_files=None, exclude_paths=None):
    python_files = []
    if exclude_files is None:
        exclude_files = []
    if exclude_paths is None:
        exclude_paths = []

    for root, dirs, files in os.walk(root_directory):
        dirs[:] = [d for d in dirs if os.path.join(root, d) not in exclude_paths]

        for file in files:
            if file.endswith('.py') and file not in exclude_files:
                python_files.append(os.path.join(root, file))
    return python_files


class MutationTesting:
    """
    test_paths: a dictionary with two keys: 'directories' and 'files'
    """
    def __init__(self, root_directory, test_paths, test_file_pattern='test_*.py'):
        self.current_source_ast_tree = None
        self.current_source_code = None
        self.ast_extractor = ASTExtractor()
        self.pattern_detector = PatternDetector(ALL_OPERATORS)
        self.root_directory = root_directory
        self.test_paths = test_paths
        self.test_file_pattern = test_file_pattern
        self.test_runner = UnittestRunner()

    def __initialize_source_code(self, source_code_path):
        self.current_source_code = open(source_code_path, 'r').read()
        self.current_source_ast_tree = ast.parse(self.current_source_code)

    def __initialize_test_runner(self):
        self.test_runner.create_test_suite(self.test_paths, self.test_file_pattern)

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

    def run(self):
        python_files = get_python_files(self.root_directory, self.test_paths['files'], self.test_paths['directories'])
        for source_code_path in python_files:
            self.__initialize_source_code(source_code_path)
            self.detect_patterns()
            for pattern in self.pattern_detector.get_patterns():
                copy_source_file(source_code_path)
                change_source_file(source_code_path, self.mutate_code(pattern))
                print(pattern.operator)
                print(self.get_test_result())
                revert_source_file(source_code_path)
