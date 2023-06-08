import ast


class ASTExtractor(ast.NodeVisitor):
    def __init__(self):
        self.nodes = []

    def generic_visit(self, node):
        self.nodes.append(node)
        ast.NodeVisitor.generic_visit(self, node)

    def get_nodes(self):
        return self.nodes
