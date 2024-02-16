from mutation_testing.detection.pattern import Pattern
from mutation_testing.detection.utils import load_dynamic_patterns_from_file, DYNAMIC_PATTERN_FILENAME


class PatternDetector:
    def __init__(self, operators, dynamic_patterns_file=DYNAMIC_PATTERN_FILENAME):
        self.patterns = []
        self.operators = operators
        self.dynamic_patterns_file = dynamic_patterns_file
        self.equivalent_patterns = []

    @staticmethod
    def get_static_patterns(node, operators, filename):
        pass
        # static_patterns = []
        # for operator in operators:
        #     if operator.is_pattern(node):
        #         static_pattern = Pattern(
        #             node, operator, filename, "static")
        #         static_patterns.append(static_pattern)
        # return static_patterns

    @staticmethod
    def get_dynamic_patterns(filename=DYNAMIC_PATTERN_FILENAME):
        dynamic_patterns = load_dynamic_patterns_from_file(filename)
        return dynamic_patterns

    def get_patterns(self):
        dynamic_patterns = self.get_dynamic_patterns()
        static_patterns = self.get_static_patterns() # TODO
        return static_patterns + dynamic_patterns

    def get_equivalent_patterns(self):
        return self.equivalent_patterns
