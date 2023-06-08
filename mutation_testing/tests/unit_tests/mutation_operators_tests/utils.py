import ast


class ASTNodeHelper(ast.NodeVisitor):
    def __init__(self):
        self.nodes = []

    def generic_visit(self, node):
        self.nodes.append(node)
        ast.NodeVisitor.generic_visit(self, node)

    def get_nodes(self):
        return self.nodes


def get_ast_nodes(file_path):
    ast_node_helper = ASTNodeHelper()
    with open(file_path, "r") as source_code_file:
        source_code = source_code_file.read()
    ast_node_helper.visit(ast.parse(source_code))
    return ast_node_helper.get_nodes()
