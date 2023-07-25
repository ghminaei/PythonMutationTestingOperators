class Pattern:
    def __init__(self, node, operator):
        self.operator = operator
        self.node = node
        self.line = node.lineno


class PatternDetector:
    def __init__(self, operators):
        self.patterns = []
        self.operators = operators

    def detect(self, node):
        for operator in self.operators:
            if operator.is_pattern(node):
                self.patterns.append(Pattern(node, operator))

    def get_patterns(self):
        return self.patterns
