import ast


class LocationVisitor(ast.NodeVisitor):
    def __init__(self, location, node_type=None):
        self.location = location
        self.node_type = node_type
        self.found_node = None

    def visit(self, node):
        if hasattr(node, 'lineno') and hasattr(node, 'col_offset'):
            start_location = (node.lineno, node.col_offset)
            end_location = (node.end_lineno, node.end_col_offset)

            if start_location <= self.location <= end_location:
                if self.node_type is None or isinstance(node, self.node_type):
                    self.found_node = node

        self.generic_visit(node)


def get_ast_node_by_location(pattern_location, node_type=None):
    filename = pattern_location.filename
    start_line = pattern_location.start_line
    start_col = pattern_location.start_col
    with open(filename) as f:
        source_code = f.read()
    source_code_tree = ast.parse(source_code)
    visitor = LocationVisitor((start_line, start_col), node_type=node_type)
    visitor.visit(source_code_tree)
    found_node = visitor.found_node
    return found_node
