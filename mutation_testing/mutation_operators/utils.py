import ast


def is_node_call(node):
    return isinstance(node, ast.Call)


def is_node_type_call(node, type_name):
    return is_node_call(node) and hasattr(node.func, 'id') and node.func.id == type_name


def is_node_literal_type(node, type_name):
    return isinstance(node, ast.Constant) and isinstance(node.value, type_name)
