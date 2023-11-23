from mutation_testing.detection.pattern import StaticPattern
from mutation_testing.detection.utils import load_dynamic_patterns_from_file, DYNAMIC_PATTERN_FILENAME


class PatternDetector:
    def __init__(self, operators, dynamic_patterns_file=DYNAMIC_PATTERN_FILENAME):
        self.patterns = []
        self.operators = operators
        self.dynamic_patterns_file = dynamic_patterns_file
        self.equivalent_patterns = []

    @staticmethod
    def get_static_patterns(node, operators, filename):
        static_patterns = []
        for operator in operators:
            if operator.is_pattern(node):
                static_pattern = StaticPattern(
                    node, operator, filename, operator.is_only_static)
                static_patterns.append(static_pattern)
        return static_patterns

    @staticmethod
    def get_dynamic_patterns(filename=DYNAMIC_PATTERN_FILENAME):
        dynamic_patterns = load_dynamic_patterns_from_file(filename)
        return dynamic_patterns

    def detect(self, node, filename):
        static_patterns = self.get_static_patterns(node, self.operators, filename)
        dynamic_patterns = self.get_dynamic_patterns(self.dynamic_patterns_file)

        for static_pattern in static_patterns:
            if static_pattern.is_only_static:
                self.patterns.append(static_pattern)
                continue
            found_in_dynamic = False
            for dynamic_pattern in dynamic_patterns:
                if static_pattern == dynamic_pattern:
                    self.patterns.append(static_pattern)
                    found_in_dynamic = True
                    break

            if not found_in_dynamic:
                self.equivalent_patterns.append(static_pattern)

        for dynamic_pattern in dynamic_patterns:
            if dynamic_pattern not in self.patterns:
                self.patterns.append(dynamic_pattern)

    def get_patterns(self):
        return self.patterns

    def get_equivalent_patterns(self):
        return self.equivalent_patterns
