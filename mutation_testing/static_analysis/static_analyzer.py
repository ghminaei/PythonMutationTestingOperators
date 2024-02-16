import ast

from mutation_testing.static_analysis import ASTExtractor
from mutation_testing.mutation_operators import MutationOperators
from mutation_testing.detection.pattern import PatternLocation, Pattern, PatternType

STATIC_PATTERN_FILENAME = 'static_patterns.json'


class StaticAnalyzer:
    def __init__(self, static_patterns_file=STATIC_PATTERN_FILENAME):
        self.static_patterns_file = static_patterns_file

    @staticmethod
    def get_static_patterns(nodes, operators=MutationOperators.operators(), filename=STATIC_PATTERN_FILENAME):
        static_patterns = []
        for node in nodes:
            for operator in operators:
                if operator.is_pattern(node):
                    pattern_location = PatternLocation(
                        filename=filename,
                        start_line=node.lineno,
                        start_col=node.col_offset,
                        end_line=node.end_lineno,
                        end_col=node.end_col_offset,
                        node_name=node.func.attr if hasattr(node, 'func') and hasattr(node.func, 'attr') else None
                    )
                    static_pattern = Pattern(
                        node, operator, PatternType.STATIC, pattern_location)
                    static_patterns.append(static_pattern)
        return static_patterns

    @staticmethod
    def get_ast_nodes(filename):
        with open(filename, 'r') as f:
            source_code = f.read()
            tree = ast.parse(source_code)
            extractor = ASTExtractor()
            extractor.visit(tree)
            all_nodes = extractor.get_nodes()
        return all_nodes

    def analyze(self, python_files):
        for file in python_files:
            nodes = self.get_ast_nodes(file)
            static_patterns = self.get_static_patterns(nodes)
            # write to file

    def find_pattern_locations(self, dynamic_patterns):
        pass
        # todo: use this instead of utils in detection
