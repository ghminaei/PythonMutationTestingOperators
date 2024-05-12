import ast


class ASTExtractor(ast.NodeTransformer):
    """
    This class is used to extract all the nodes from the AST and also set the parent of each node
    usage:
        ast_tree = ast.parse(code)
        extractor = ASTExtractorParents()
        extractor.visit(ast_tree)
        nodes = extractor.get_nodes()

    """
    parent = None

    def __init__(self):
        self.nodes = []

    def visit(self, node):
        self.nodes.append(node)
        node.parent = self.parent
        self.parent = node
        node = super().visit(node)
        if isinstance(node, ast.AST):
            self.parent = node.parent

        return node

    def get_nodes(self):
        return self.nodes
