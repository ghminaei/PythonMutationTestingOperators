import ast

from mutation_testing.constants import STATIC_PATTERN_FILENAME
from mutation_testing.static_analysis import ASTExtractor
from mutation_testing.mutation_operators import MutationOperators
from mutation_testing.detection import PatternLocation, Pattern, PatternStatus, store_patterns_to_file


class StaticAnalyzer:
    def __init__(self):
        self.static_patterns = []

    @staticmethod
    def get_static_patterns(
            nodes,
            operators=MutationOperators.operators(),
            filename=STATIC_PATTERN_FILENAME
    ):
        static_patterns = []
        for node in nodes:
            for operator in operators:
                if not operator.static_analysis:
                    continue
                if operator.get_pattern_status(node) == PatternStatus.STATIC:
                    pattern_location = PatternLocation(
                        filename=filename,
                        start_line=node.lineno,
                        start_col=node.col_offset,
                        end_line=node.end_lineno,
                        end_col=node.end_col_offset,
                        node_name=node.func.attr if hasattr(node, 'func') and hasattr(node.func, 'attr') else None
                    )
                    static_pattern = Pattern(node, operator, PatternStatus.STATIC, pattern_location)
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
            self.static_patterns.extend(self.get_static_patterns(nodes))
        store_patterns_to_file(self.static_patterns, STATIC_PATTERN_FILENAME)

    def find_pattern_locations(self, dynamic_patterns):
        pass
        # todo: use this instead of utils in detection
