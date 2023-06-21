import ast

from ast_extractor import ASTExtractor
from mutation_operators import ALL_OPERATORS
from detection import PatternDetector
from running_test_cases import UnittestRunner
from mutator import mutate_source_tree
from .utils import revert_source_file, copy_source_file, change_source_file


class MutationTesting:
    def __init__(self, source_code, test_code_file):
        self.ast_extractor = ASTExtractor()
        self.pattern_detector = PatternDetector(ALL_OPERATORS)
        self.source_code = source_code
        self.test_code_file = test_code_file
        self.test_runner = UnittestRunner()
        self.source_ast_tree = ast.parse(self.source_code)

    def __initialize_test_runner(self):
        self.test_runner.create_test_suite(self.test_code_file)

    def detect_patterns(self):
        self.ast_extractor.visit(self.source_ast_tree)
        for node in self.ast_extractor.get_nodes():
            self.pattern_detector.detect(node)

    def mutate_code(self, pattern):
        mutated_tree = mutate_source_tree(
            pattern.node, pattern.operator.mutate(pattern.node), self.source_ast_tree)
        return ast.unparse(mutated_tree)

    def get_test_result(self):
        self.test_runner.run_tests()
        return self.test_runner.get_result()

    def run(self):
        self.detect_patterns()
        for pattern in self.pattern_detector.get_patterns():
            copy_source_file(self.source_code)
            change_source_file(self.source_code, self.mutate_code(pattern))
            print(self.get_test_result())
            revert_source_file(self.source_code)
