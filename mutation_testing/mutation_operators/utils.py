import ast


def is_node_call(node):
    return isinstance(node, ast.Call)


def is_node_type_call(node, type_name):
    return is_node_call(node) and hasattr(node.func, 'id') and node.func.id == type_name


def is_node_literal_type(node, type_name):
    return isinstance(node, ast.Constant) and isinstance(node.value, type_name)


def is_node_literal(node):
    return isinstance(node, ast.Constant)


def detect_argument_function_type_mismatch(call_data, func_name, arg_type):
    if call_data.get("call").__name__ == func_name:
        if type(call_data.get("pos_args")[0]) is not arg_type:
            return True
    return False
