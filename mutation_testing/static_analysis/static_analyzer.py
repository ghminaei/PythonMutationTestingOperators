import ast

from mutation_testing.constants import STATIC_PATTERN_FILENAME
from mutation_testing.static_analysis import ASTExtractor
from mutation_testing.mutation_operators import MutationOperators
from mutation_testing.detection import PatternLocation, Pattern, PatternStatus, PatternData, store_patterns_to_file


class StaticAnalyzer:
    def __init__(self):
        self.static_patterns = []


    # def collect_static_patterns(self):
    #     for sp in self.static_patterns:
    #         print(sp)

    @staticmethod
    def get_static_patterns(
            nodes,
            filename,
            operators=MutationOperators.operators(),
    ):
        static_patterns = []
        for node in nodes:
            for operator in operators:
                if not operator.static_analysis:
                    continue
                pattern_status, _ = operator.get_pattern_status(node)
                if pattern_status == PatternStatus.STATIC:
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
            new_static_patterns = self.get_static_patterns(nodes, file)
            unique_static_patterns = self.get_unique_static_patterns(new_static_patterns)
            self.static_patterns.extend(unique_static_patterns)
        store_patterns_to_file(self.static_patterns, STATIC_PATTERN_FILENAME)

    def find_pattern_locations(self, dynamic_patterns):
        pass
        # todo: use this instead of utils in detection

    def get_unique_static_patterns(self, new_static_patterns):
        unique_static_patterns = []
        for pattern in new_static_patterns:
            if pattern not in self.static_patterns:
                unique_static_patterns.append(pattern)
        return unique_static_patterns
