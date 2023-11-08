class Pattern:
    def __init__(self, node, operator):
        self.operator = operator
        self.node = node
        self.line = node.lineno
