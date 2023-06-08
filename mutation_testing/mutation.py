import ast

from ast_extractor import ASTExtractor
from mutation_operators import ALL_OPERATORS
from detection import PatternDetector


class MutationTesting:
    def __init__(self, source_code):
        self.ast_extractor = ASTExtractor()
        self.pattern_detector = PatternDetector(ALL_OPERATORS)
        self.source_code = source_code

    def detect_patterns(self):
        self.ast_extractor.visit(ast.parse(self.source_code))
        for node in self.ast_extractor.get_nodes():
            self.pattern_detector.detect(node)

    def mutate(self, pattern):
        p = pattern.operator.mutate(pattern.node)
        print(p)
        # do something with the mutated code

    def run(self):
        self.detect_patterns()
        for pattern in self.pattern_detector.get_patterns():
            self.mutate(pattern)
            # do something with the mutated code
